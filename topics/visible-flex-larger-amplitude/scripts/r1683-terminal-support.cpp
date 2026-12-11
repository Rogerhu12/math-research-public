// Upper certificate for a normal perpendicular to the proposed crossing vector.
// All cosine and sine evaluations below use finite polynomials.
#include <bits/stdc++.h>
using namespace std;
constexpr int NT=170,K=40,CM=5560,C0=4000;
constexpr double dt=.01,h=dt/K,guard=1.e-8;
double sn(double x){
 double s=x,v=x;
 for(int i=2;i<=24;i+=2){v*=-x*x/(i*(i+1));s+=v;}return s;
}
double cs(double x){
 double s=1,v=1;
 for(int i=1;i<=23;i+=2){v*=-x*x/(i*(i+1));s+=v;}return s;
}
int main(){
 vector<double> a(CM+1),b(CM+1),m(CM+1);
 vector<double> rad(K+2);
 for(int j=0;j<=K+1;j++){
  int d=max(0,j-1);double x=sqrt(double(K*K-d*d))/K+1.e-10;
  assert(x*x*(K*K)>double(K*K-d*d));
  rad[j]=x;
 }
 vector<array<double,2*K+3>> w(CM+1),c(CM+1);
 for(int i=0;i<=CM;i++){
   double x=i*h;m[i]=cs(x);
   for(int j=max(0,i-K-1);j<=min(CM,i+K+1);j++){
     double y=.5*((i+j+2)*h+dt);
     w[i][j-i+K+1]=sn(y)/cs(y)*rad[abs(j-i)]+guard;
     c[i][j-i+K+1]=1-cs(y)+guard;
   }
 }
 cout<<setprecision(14);
 for(int j=0;j<16;j++){
   double q=(1-sn(.1*j))/cs(.1*j)+guard;
   double best=-3,result[15]={};
   for(int edge=0;edge<2;edge++){
    double angle=min(1.570796326795,.1*(j+edge)),S=sn(angle),C=cs(angle);
    if(angle>1.57079){C=0;S=1;}
    double linear=max(4*C,3.6696*C+1.1328*S);
    fill(a.begin(),a.end(),-1000);a[0]=0;
    for(int step=1;step<=NT;step++){
      double R=step*dt,tt=NT*dt-R/2;
      int n=min({CM,step*K,C0+(NT-step)*K});
      for(int i=0;i<=n;i++){
        double B=-1000;
        double x=max(0.,i*h-dt),u=x-sn(x);
        double H=R-u+guard,J=R*tt-(NT*dt-R)*u-(x*x*.5-1+m[max(0,i-K)])+guard;
        for(int k=max(0,i-K-1);k<=min(CM,i+K+1);k++){
          int f=k-i+K+1;
          double W=w[i][f],d=max(0.,J*W-q*H);
          double cost=C*c[i][f]+H*S*W+.5*C*(J*W*W-d*d/J);
          B=max(B,a[k]+dt*cost);
        }
        b[i]=B+guard;
      }
      for(int i=n+1;i<=min(CM,n+2*K+4);i++)b[i]=-1000;
      swap(a,b);
      if(step>=156){
        double p=-50;
        for(int i=0;i<=min(n,C0);i++){
          double u=linear*m[i]-max(1.56,R-dt)*C+a[i];
          p=max(p,u);
        }
        result[step-156]=max(result[step-156],p+guard);
        best=max(best,p+guard);
      }
    }
   }
   cout<<"support "<<j<<" "<<best*1.00126;
   for(double d:result)cout<<" "<<d*1.00126;
   cout<<endl;
 }
}
