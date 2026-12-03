#include <array>
#include <algorithm>
#include <vector>
#include <set>
#include <iostream>
#include <fstream>
#include <random>
#include <stdexcept>
#include <gmpxx.h>
using namespace std;
int p; string workdir;
int d,N,mid,ca,cb;
struct F {array<int,144> v{}; F(long x=0) {v[0]=(x%p+p)%p;} };
bool operator==(const F&a,const F&b){return a.v==b.v;}
bool operator!=(const F&a,const F&b){return !(a==b);}
F operator+(const F&a,const F&b){F w;for(int j=0;j<N;j++)w.v[j]=(a.v[j]+b.v[j])%p;return w;}
F operator-(const F&a,const F&b){F w;for(int j=0;j<N;j++)w.v[j]=(a.v[j]+p-b.v[j])%p;return w;}
F operator*(const F&a,const F&b){
  array<int,287> t{};
  for(int i=0;i<N;i++) if(a.v[i]) for(int j=0;j<N;j++)t[i+j]+=a.v[i]*b.v[j];
  for(int j=2*N-2;j>=N;j--){int h=t[j]%p;t[j-N]+=(p-cb)*h;t[j-N+mid]+=(p-ca)*h;}
  F w;for(int i=0;i<N;i++)w.v[i]=t[i]%p;return w;
}
F fpow(F x,mpz_class k){F u(1);while(k>0){if(mpz_odd_p(k.get_mpz_t()))u=u*x;k>>=1;if(k>0)x=x*x;}return u;}
mpz_class power(int b,int n){mpz_class x;mpz_ui_pow_ui(x.get_mpz_t(),b,n);return x;}
int deg(vector<int>a){int l=a.size()-1;while(l>=0&&!a[l])l--;return l;}
int inv7(int x){for(int j=1;j<p;j++)if((x*j)%p==1)return j;throw runtime_error("inv");}
bool coprime(F a){
 vector<int> u(N+1),v(a.v.begin(),a.v.begin()+N);u[N]=1;u[mid]=ca;u[0]=cb;
 for(int h;(h=deg(v))>0;){for(int j=deg(u);j>=h;j--){int t=u[j]*inv7(v[h])%p;for(int l=0;l<=h;l++)u[j-h+l]=(u[j-h+l]+(p-t)*v[l])%p;}swap(u,v);}
 return deg(v)==0;
}
bool irr(){
 F X;X.v[1]=1;F a=X;
 for(int j=1;j<=N;j++){a=fpow(a,p);if(j==N/2 || (N==136&&j==N/17)||((N==144||N==48)&&j==N/3))if(!coprime(a-X))return false;}
 return a==X;
}
void choosemod(){
 for(mid=1;mid<N;mid++)for(ca=1;ca<p;ca++)for(cb=1;cb<p;cb++)if(irr()){cerr<<"modulus x^"<<N<<"+"<<ca<<"x^"<<mid<<"+"<<cb<<endl;return;}
 throw runtime_error("no trinomial");
}
mt19937 rng(219137);F randF(){F a;for(int j=0;j<N;j++)a.v[j]=rng()%p;return a;}
mpz_class fieldsize,oddpart;int twos;F nonres,I;
bool sqrtF(F a,F &r){
 if(a==F()){r=F();return true;}F t=fpow(a,oddpart),tt=t;
 for(int j=1;j<twos;j++)tt=tt*tt;
 if(tt!=F(1))return false;
 F x=fpow(a,(oddpart+1)/2),c=nonres;int m=twos;
 while(t!=F(1)){int i=0;tt=t;while(tt!=F(1)&&i<=m){tt=tt*tt;i++;}if(i>=m)throw runtime_error("sqrt");
 F b=c;for(int j=0;j<m-i-1;j++)b=b*b;x=x*b;c=b*b;t=t*c;m=i;}
 r=x;return true;
}
struct P {F x,y,z;P():x(),y(1),z(){} P(F a,F b,F c):x(a),y(b),z(c){}};
P twice(P A){if(A.z==F()||A.y==F())return P();F xx=A.x*A.x, yy=A.y*A.y, yyyy=yy*yy, zz=A.z*A.z;
 F s=F(2)*((A.x+yy)*(A.x+yy)-xx-yyyy),m=F(3)*xx-zz*zz, x=m*m-F(2)*s;
 return P(x,m*(s-x)-F(8)*yyyy,(A.y+A.z)*(A.y+A.z)-yy-zz);}
P add(P A,P B){if(A.z==F())return B;if(B.z==F())return A;F za=A.z*A.z,zb=B.z*B.z,u=A.x*zb,v=B.x*za,
 s=A.y*zb*B.z,ss=B.y*za*A.z;if(u==v)return s==ss?twice(A):P();F h=v-u,i=F(4)*h*h,j=h*i,r=F(2)*(ss-s),vv=u*i,x=r*r-j-F(2)*vv;
 return P(x,r*(vv-x)-F(2)*s*j,((A.z+B.z)*(A.z+B.z)-za-zb)*h);}
P times(P a,mpz_class m){P w;while(m>0){if(mpz_odd_p(m.get_mpz_t()))w=add(w,a);m>>=1;if(m>0)a=twice(a);}return w;}
P cm(P A){return P(F()-A.x,I*A.y,A.z);}
bool eq(P a,P b){if(a.z==F()||b.z==F())return a.z==b.z;F t=a.z*a.z,s=b.z*b.z;return a.x*s==b.x*t && a.y*s*b.z==b.y*t*a.z;}
int leg(int x,int l){x%=l;if(!x)return 0;int y=1;for(int i=0;i<(l-1)/2;i++)y=(y*x)%l;return y==1?1:-1;}
vector<int> traceV,traceI;
void traces(){traceV.assign(N,0);traceI.assign(N,0);traceV[0]=N%p;
 for(int n=1;n<N;n++){int s=0;for(int j=1;j<n;j++)if(N-j==mid)s+=ca*traceV[n-j];if(N-n==mid)s+=n*ca;traceV[n]=(p-s%p)%p;}
 F X;X.v[1]=1;F b=I;for(int j=0;j<N;j++){int s=0;for(int k=0;k<N;k++)s+=traceV[k]*b.v[k];traceI[j]=s%p;b=b*X;}
}
int padd(int a,int b){return (a%p+b%p)%p+p*((a/p+b/p)%p);}
int pmul(int a,int b){return ((a%p)*(b%p)+p*p-(a/p)*(b/p))%p+p*(((a%p)*(b/p)+(a/p)*(b%p))%p);}
int neg(int a){return (p-a%p)%p+p*((p-a/p)%p);}
int pinv(int a){for(int j=1;j<p*p;j++)if(pmul(a,j)==1)return j;throw runtime_error("inv0");}
int tr(F x){int s=0,t=0;for(int j=0;j<N;j++){s+=traceV[j]*x.v[j];t+=traceI[j]*x.v[j];}
 return (((p+1)/2)*s)%p+p*((((p-1)/2)*t)%p);}
vector<int> bm(const vector<int>&s){
 vector<int> c(1,1),b(1,1);int l=0,m=1,bb=1;
 for(int n=0;n<(int)s.size();n++){int h=s[n];for(int j=1;j<=l;j++)h=padd(h,pmul(c[j],s[n-j]));
 if(!h){m++;continue;}auto old=c;int v=pmul(neg(h),pinv(bb));if(c.size()<b.size()+m)c.resize(b.size()+m);
 for(int i=0;i<(int)b.size();i++)c[i+m]=padd(c[i+m],pmul(v,b[i]));
 if(2*l<=n){l=n+1-l;b=old;bb=h;m=1;}else m++;}
 c.resize(l+1);return c;
}
struct Mark{F y,z;int sign,length;};
void compute(int curve){
 d=curve;int e=d==137?68:(p==7?24:72);N=2*e;choosemod();fieldsize=power(p,N);oddpart=fieldsize-1;twos=0;while(mpz_even_p(oddpart.get_mpz_t())){oddpart>>=1;twos++;}
 for(;;){F x=randF();nonres=fpow(x,oddpart);F a=nonres;for(int j=1;j<twos;j++)a=a*a;if(a==F(p-1))break;}
 if(!sqrtF(F(p-1),I))throw runtime_error("sqrt -1");traces();P C(I,F(1)-I,F(1));
 mpz_class n=power(p,e)-1;if((n%d)!=0)throw runtime_error("group size");
 P G;for(;;){F x=randF(),y;if(!sqrtF(x*x*x-x,y))continue;G=times(P(x,y,F(1)),n/d);bool ok=true;
 vector<int> ls=(d==137?vector<int>{137}:vector<int>{3,73});for(int l:ls){P h=times(G,d/l);if(h.z==F())ok=false;
 if(l%4==1){P cur;for(int j=0;j<l;j++){if(eq(cm(h),cur))ok=false;cur=add(cur,h);}}}
 if(ok)break;}
 if(times(G,d).z!=F())throw runtime_error("wrong torsion");vector<P> xs(d),ys(d);ys[0]=C;for(int j=1;j<d;j++){xs[j]=add(xs[j-1],G);ys[j]=add(ys[j-1],cm(G));}
 vector<bool> seen(d*d);vector<Mark> marks;int count=0;
 for(int a=0;a<d;a++)for(int b=0;b<d;b++){if(seen[a*d+b])continue;int nm=a*a+b*b;int sign=d==137?leg(nm,137):leg(nm,3)*leg(nm,73);if(!sign)continue;
 int h=a,j=b,len=0;do{seen[h*d+j]=true;h=(d-p)*h%d;j=(d-p)*j%d;len++;}while(a!=h||b!=j);
 P v=add(xs[a],ys[b]);if(v.x==F()||v.z==F())throw runtime_error("tame collision");marks.push_back({v.y,v.x*v.z,sign,len});count+=len;}
 if(count!=(d==137?136*136:8*72*72))throw runtime_error("count");vector<F> acc(marks.size()+1,F(1));for(int j=0;j<(int)marks.size();j++)acc[j+1]=acc[j]*marks[j].z;
 F inv=fpow(acc.back(),fieldsize-2);ofstream out(workdir+"/q2marks-"+to_string(p)+"-"+to_string(d)+".txt");if(!out)throw runtime_error("failed to open mark output");
 for(int j=(int)marks.size()-1;j>=0;j--){auto m=marks[j];F v=m.y*(acc[j]*inv);inv=inv*m.z;F pow(1);vector<int> seq;for(int h=0;h<=2*m.length+2;h++){seq.push_back(tr(pow));pow=pow*v;}auto pol=bm(seq);
 if((int)pol.size()<=1||m.length%((int)pol.size()-1)!=0)throw runtime_error("bad minpoly");
 out<<m.sign<<" "<<m.length/((int)pol.size()-1);for(auto a:pol)out<<" "<<a;out<<"\n";}
 cerr<<"wrote "<<d<<" "<<marks.size()<<" orbits, "<<count<<" marked points"<<endl;
}
int main(int argc,char**argv){if(argc!=3)throw runtime_error("usage: marks prime existing_output_directory"); p=stoi(argv[1]);workdir=argv[2];if(p!=7&&p!=11)throw runtime_error("prime must be 7 or 11");compute(137);compute(219);}

