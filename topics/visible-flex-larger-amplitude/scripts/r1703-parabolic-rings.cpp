// Four marks on an actual ring crossing parabolic curvature.
#include <bits/stdc++.h>
using namespace std;
constexpr double pi=3.141592653589793;
struct V{
 double x,y,z;
 V operator+(V b)const{return{x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return{x-b.x,y-b.y,z-b.z};}
 V operator*(double b)const{return{x*b,y*b,z*b};}
 double dot(V b)const{return x*b.x+y*b.y+z*b.z;}
 double h() const{return hypot(x,y);}
};
using A=array<double,13>;
double sq(double x){return x*x;}
template<size_t N> double poly(array<double,N> a,double z){
 for(int j=N-1;j>0;--j)for(int k=0;k<j;k++)a[k]+=(a[k+1]-a[k])*z;
 return a[0];
}
struct Point{
 double u,z,b,db,cb,sb,q,y,h,t,f,ct,st,Q,M,L;
 V C,T,E,N;
};
double solve(A x,int n,int trial,bool show=false){
 const double h=pi/2/n,r=x[0],d=3.99;
 vector<Point> v(n+1);
 array<double,6>b;array<double,5>db,c;
 for(int i=0;i<6;i++)b[i]=x[i+1];
 for(int i=0;i<5;i++){db[i]=5*(b[i+1]-b[i]);c[i]=exp(x[i+7]);}
 double num=0,den=0,fmax=0;
 for(int i=0;i<=n;i++){
   auto&t=v[i];t.u=i*h;t.z=sq(sin(t.u));t.b=poly(b,t.z);t.db=poly(db,t.z);t.cb=cos(t.b);t.sb=sin(t.b);t.q=t.z*poly(c,t.z);
   double w=i==0||i==n?.5:1;
   num+=w*t.sb;den+=w*t.q*t.cb;
 }
 if(min(num,den)<=.0001)return 2e4+1e3*max(0.,.0001-min(num,den));
 double a=num/den,sum=0;
 for(int i=0;i<=n;i++){
   auto&t=v[i];t.q*=a;t.y=t.q*t.cb-t.sb;t.f=t.cb+t.q*t.sb;
   if(i)sum+=h*(t.y+v[i-1].y)*.5;
   t.t=sum;fmax=max(fmax,abs(sum));
 }
 double p=min(1.,1.2/max(1.e-15,fmax));
 for(int it=0;it<9;it++){
   double F=-n,dF=0;
   for(int i=0;i<=n;i++){
    auto&t=v[i];double w=i==0||i==n?.5:1,z=p*t.t,cs=cos(z),f=w*t.f/cs;
    F+=p*f;dF+=f*(1+z*sin(z)/cs);
   }
   if(!(dF>1.e-10))return 1.e4;
   p=clamp(p-F/dF,.0001,1.56/max(1.e-10,fmax));
   if(abs(F)<1.e-11)break;
 }
 double m0=2*db[0]+p*p*cos(b[0])*sin(b[0]);
 double mx=0,dm=0,wr=10,jr=10,sph=10,hr=0,tube=0,angular=0;
 for(int i=0;i<=n;i++){
  auto&t=v[i];t.t*=p;t.st=sin(t.t);t.ct=cos(t.t);t.f*=p/t.ct;
  t.Q=t.q*p;t.M=t.db*sin(2*t.u)-t.f*t.st;t.L=i?sq(t.M)/t.Q:sq(m0)/(a*c[0]*p);
  mx=max(mx,(t.L+t.Q)/r);
  tube+=sq(max(0.,(t.L+t.Q)/r-.96));
  angular+=sq(min(0.,t.f-.15));
  t.h=i?v[i-1].h+h*(t.f+v[i-1].f)/2:0;
  V e{cos(t.h),sin(t.h),0},l{-e.y,e.x,0},z{0,0,1},g=z*t.ct-l*t.st;
  t.T=l*t.ct+z*t.st;t.E=e*t.cb+g*t.sb;t.N=g*t.cb-e*t.sb;
  t.C=i?v[i-1].C+(t.T+v[i-1].T)*(r*h/2):V{};
 }
 auto&a0=v.front(),&a1=v.back();double H=a1.C.z,A0=-a1.C.x,A1=a1.C.y,W=hypot(A0-A1,H),z0=H*.5+x[12];
 if(abs(a1.h-pi/2)>1.e-6)return 2000+abs(a1.h-pi/2);
 double local=0,wide=0,balls=0,top=0,tail=0,gap=1.e6;
 for(int i=0;i<=n;i++){
   auto&t=v[i];t.C=t.C+V{A0,0,-z0};hr=max(hr,t.C.h());dm=max(dm,sqrt(t.C.dot(t.C)));
   wide+=sq(max(0.,sqrt(t.C.dot(t.C))-4.5));
   for(double g:{-1.,0.,1.}){
    V y=t.C+t.N*g,w=t.T*(r-g*t.Q)-t.E*(g*t.M),f=t.E*(r-g*t.Q)+t.T*(g*t.M);
    double q=(y.x*w.y-y.y*w.x)/max(.00001,r*y.h()),j=(y.x*f.x+y.y*f.y)/max(.00001,r*y.h());
    wr=min(wr,q);jr=min(jr,j);
    local+=sq(min(0.,q-.11))+sq(min(0.,j-.11))+sq(min(0.,y.h()-.5));
    if(g){
     double D=hypot(y.h()-d,y.z-g);
     sph=min(sph,D);balls+=sq(min(0.,D-2.02));
    }
   }
   double U=hypot(t.C.h()+d,t.C.z);gap=min(gap,9.94-U);
   top+=sq(max(0.,U-9.8));
   if(show&&i%(max(1,n/8))==0)cout<<"ray "<<t.u<<" "<<t.C.x<<" "<<t.C.y<<" "<<t.C.z<<" "<<t.E.z<<" "<<t.N.z<<" "<<t.Q<<" "<<t.M<<" "<<t.L<<'\n';
 }
 double shadow=H-2-a0.cb-a1.cb;
 double mainCost=30*sq(max(0.,mx-.965))+60*sq(min(0.,wr-.08))+60*sq(min(0.,jr-.08))+10*sq(min(0.,m0-.23))+5*sq(min(0.,m0+.05))+
 6*sq(min(0.,W-2.06))+5*sq(min(0.,A0*A1-H*H*.5-.25))+5*sq(max(0.,dm-4.56))+40*(tube+local+angular+wide+top)/n;
 double exterior=4*(sq(min(0.,z0-1.-a0.cb-.01))+sq(min(0.,H-z0-1.-a1.cb-.01)))+12*sq(min(0.,sph-2.02))+36*balls/n+
 4*sq(max(0.,a0.sb+.1))+4*sq(min(0.,a1.sb-.1));
 double loss=mainCost+.0001*(r*r+sq(m0)+sq(x[12]))+.00008*(sq(db[0])+sq(db[4]));
 if(trial==0)loss+=.03*(mx+max(0.,.3-jr)+max(0.,.3-wr))-.002*W;
 if(trial==1)loss+=exterior;
 if(trial==2)loss+=exterior*.12+sq(min(0.,shadow-.06))+sq(min(0.,H-2.6));
 if(show){cout<<"candidate "<<trial<<" "<<n<<" "<<loss<<" "<<p<<" "<<r<<" "<<mx<<" "<<W<<" "<<A0<<" "<<A1<<" "<<H<<" "<<z0<<" "<<shadow<<" "<<m0<<" "<<a0.L<<" "<<-a0.L*(m0+p*a0.L)<<" "<<wr<<" "<<jr<<" "<<dm<<" "<<sph<<" "<<gap<<" "<<mainCost<<" "<<exterior<<endl;}
 return isfinite(loss)?loss:10000.;
}
int main(){
 mt19937_64 rng(397089);
 uniform_real_distribution<double>U(0.,1.);
 A lo={2.,-1.44,-1.6,-1.8,-1.,-.4,.2,-2.,-2.,-2.,-2.,-2.,-.9}, hi={5.2,-.02,1.2,1.8,2.1,2.,1.44,2.,2.,2.,2.,2.,.9};
 A best={3.6,-.6,-.36,.1,.9,1.,1.,0.,0.,0.,0.,0.,0.};
 cout<<setprecision(17);
 for(int t:{0,1,2}){
  const int K=76;vector<A>pop(K);vector<double> f(K);
  for(int j=0;j<K;j++){
    for(int k=0;k<13;k++)pop[j][k]=j?lo[k]+U(rng)*(hi[k]-lo[k]):best[k];
    f[j]=solve(pop[j],48,t);
  }
  int b=min_element(f.begin(),f.end())-f.begin();
  for(int i=0;i<1000;i++){
   for(int j=0;j<K;j++){
    int a=U(rng)<.65?b:rng()%K,d=rng()%K,e=rng()%K,start=rng()%13;
    A y=pop[j];double r=.28+U(rng)*.55;
    for(int k=0;k<13;k++)if(k==start||U(rng)<.68)
     y[k]=clamp(pop[a][k]+r*(pop[d][k]-pop[e][k]),lo[k],hi[k]);
    double g=solve(y,48,t);
    if(g<f[j]){pop[j]=y;f[j]=g;if(g<f[b])b=j;}
   }
  }
  best=pop[b];double val=solve(best,160,t);
  for(double step=.01;step>1.e-7;step*=.52){
   for(int repeat=0;repeat<25;repeat++){
    bool ch=false;
    for(int i=0;i<13;i++)for(int j:{-1,1}){
      A w=best;w[i]=clamp(w[i]+j*step,lo[i],hi[i]);double z=solve(w,160,t);
      if(z<val){val=z;best=w;ch=true;}
    }
    if(!ch)break;
   }
  }
  cout<<"control "<<t;for(auto a:best)cout<<" "<<a;cout<<endl;
  for(int n:{256,1024,4096})solve(best,n,t,true);
 }
}
