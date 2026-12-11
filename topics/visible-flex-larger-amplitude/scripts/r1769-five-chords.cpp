// Costs from the four intermediate rim radii for all possible diameters.
#include <bits/stdc++.h>
using namespace std;
using D=long double;
static_assert(numeric_limits<D>::digits>=64);
const D pi=3.141592653589793238462L;
D sq(D x){return x*x;}
D rt(D x){assert(x>0);D y=sqrt(x);assert(y>0&&abs(y*y-x)<1.e-13L);return y;}
D sn(D x){assert(x>0&&x<1.57L);D v=x,h=x;for(int n=2;n<=22;n+=2){v*=(-x*x)/(n*(n+1));h+=v;}return h;}
D arc(D x){
 if(x==0)return 0;
 assert(x>0&&x<1);D a=asin(x)+1.e-8L;assert(sn(a)>x+1.e-12L);return a;
}
constexpr D h=1.1599L,H=1.1604L;
void test(D r,D R,D z,D w,D a,D b,D c){
 D u=1+rt(2*r*z-sq(z))-1.e-7L,U=rt(81*sq(R)-sq(h-z-R))-1+1.e-7L;
 D v=1+rt(2*r*w-sq(w))-1.e-7L,V=rt(81*sq(R)-sq(h-w-R))-1+1.e-7L;
 assert(u<U&&v<V);
 D ma=0,mb=0,mc=0,sum=0;
 int mask=0;
 auto cost=[&](D x,D y,D d,D t){
   D dist=rt(sq(x-y)+sq(d)+x*y*sq(t))+1.e-7L;
   return 2*r*arc(dist/(2*r));
 };
 for(int j=0;j<16;j++){
   D x=j&1?U:u,y=j&2?V:v,Y=j&4?V:v,X=j&8?U:u;
   D c0=cost(1,x,z,a),c1=cost(x,y,w-z,b),c2=cost(y,Y,H-2*w,c),c3=cost(Y,X,w-z,b),c4=cost(X,1,z,a);
   ma=max(ma,c0);mb=max(mb,c1);mc=max(mc,c2);
   D s=c0+c1+c2+c3+c4;
   if(s>sum)sum=s,mask=j;
 }
 D q=ma-z;
 D add=2*(2*arc(q/2)-q);
 D theta=1.2L+2*a+2*b+c;
 D far=rt(sq(h+(pi-2)*r)+sq(theta));
 cout<<setprecision(10)<<"bounds "<<r<<" "<<R<<" "<<u<<" "<<U<<" "<<v<<" "<<V<<" "<<ma<<" "<<mb<<" "<<mc<<" "<<mask<<" "<<sum<<" "<<add<<" "<<far<<" "<<far-(sum+add)*1.0000011L<<endl;
}
int main(){
 for(auto t:vector<pair<D,D>>{{.260L,.270L},{.270L,.275L},{.275L,.278L},{.278L,.279L},{.279L,.280L}})
   test(t.first,t.second,.10L,.40L,.12L,.12L,.12L);
}
