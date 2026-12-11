// Four constraints per normal from two neighbours on the level circle.
#include <bits/stdc++.h>
using namespace std;
const double pi=3.14159265358979323846,R=.285,Z=.5,d=Z-R,NEG=-1.e8;
double sq(double a){return a*a;}
double cosine(double x){
 double t=1.;
 for(int j=14;j>=1;--j)t=1-t*sq(x)/(2*j*(2*j-1));
 return t;
}
double sine(double x){
 double t=1.;
 for(int j=14;j>=1;--j)t=1-t*sq(x)/(2*j*(2*j+1));
 return x*t;
}
struct Cell{
 double lo,hi,mn;
 // z >= h[i] - k[i]*x
 double h[2],k[2];
 int j=0;
};
struct Edge{
 double da,db,w,A,B,xmax,len;
};
struct Grid{
 double D,dh,h,cs,sn,c2;
 int n;
 vector<vector<Cell>>c;
 vector<vector<vector<Edge>>> left,right;
 double disk(int i){
  return min(1.09999,.99999/cosine(dh*min(i%n,n-i%n)));
 }
 vector<Cell> cells(int i){
  double a=disk(i),b=disk(i+n*3/2),lim=D-2*R;
  double L=a+.18706,H=D-R-b+.00001;
  if(i==0||i==n){L=1.197;H=1.203;}
  if(i==1||i==n-1){L=1.197/cs;H=1.203/cs;}
  int num=max(1,int(ceil((H-L)/h)));
  vector<Cell> row;
  for(int j=0;j<num;++j){
   double l=L+(H-L)*j/num-1.e-10,u=L+(H-L)*(j+1)/num+1.e-10;
   Cell v{l,u,max(0.,(l+b-lim-.00001)/R)};
   v.j=j;
   v.h[0]=(sq(l+b)+sq(d)+sq(R)-sq(lim)-.00002)/(2*R*d);v.k[0]=(u+b)/d;
   v.h[1]=(3*sq(R)-sq(u-a)-sq(d)-.00002)/(2*R*d);v.k[1]=(u-a)/d;
   for(int f=0;f<2;f++){
    double a=v.k[f],b=v.h[f];
    if(b>1.) v.mn=max(v.mn,(a*b-sqrt(max(0.,1+a*a-b*b)+1.e-10))/(1+a*a)-1.e-9);
   }
   row.push_back(v);
  }
  return row;
 }
 double chord(const Cell&v,const Cell&w,double ca){
  double b=0;
  for(double t:{v.lo,v.hi})for(double s:{w.lo,w.hi})b=max(b,sq(t-s)+2*t*s*(1-ca));
  return sqrt(b)+1.e-10;
 }
 double length(double chord){
   if(chord>.331){throw runtime_error("chord too long");}
   double v=sq(chord/(2*R)),a=1.,t=1.;
   for(int j=1;j<=16;j++){
    t*=v*sq(2*j-1)/(2*j*(2*j+1));
    a+=t;
   }
   return chord*(a+t*v/(1-v))+1.e-9;
 }
 Edge edge(const Cell&v,const Cell&w){
  double da=cs-v.hi/w.lo-1.e-10,db=cs-v.lo/w.hi+1.e-10;
  double k=0;
  for(double r:{v.lo,v.hi})for(double s:{w.lo,w.hi})k=max(k,(r*r/s+s-2*r*cs)/(2*R));
  k+=1.e-10;
  double A=max({0.,da,-db})/sn,B=k/sn,T=1.;
  if(A>B)T=(A*B+sqrt(1+A*A-B*B))/(1+A*A)+1.e-9;
  return {da,db,k,A,B,T,length(chord(v,w,cs))};
 }
 Grid(int n0,double width,double diam):D(diam),dh(pi*2/3/n0),h(width),cs(cosine(dh)),sn(sine(dh)),c2(cosine(2*dh)),n(n0),c(n+1),left(n+1),right(n+1){
   for(int i=0;i<=n;i++)c[i]=cells(i);
   for(int i=1;i<n;i++)for(auto &b:c[i]){
    left[i].push_back({});right[i].push_back({});
    for(auto &a:c[i-1])left[i].back().push_back(edge(b,a));
    for(auto &a:c[i+1])right[i].back().push_back(edge(b,a));
   }
 }
 double maxx(const Cell&b,const Edge&p,const Edge&q){
   double x=min(p.xmax,q.xmax),a=max(p.da+q.da,-p.db-q.db);
   if(a>0)x=min(x,(p.w+q.w)/a+1.e-9);
   if(x<b.mn)return -1.;
   for(auto &t:{p,q})for(int j=0;j<2;j++){
    double H=b.h[j],K=b.k[j],A=t.A,B=t.B;
    if(H<=K*b.mn)continue;
    // Require x*x+(A*x-B)_+^2+(H-K*x)_+^2 <= 1 somewhere.
    double u=clamp(H*K/(1+K*K),b.mn,x);
    if(A*u>B)u=clamp((H*K+A*B)/(1+K*K+A*A),b.mn,x);
    if(u*K>H)u=clamp(A*B/(1+A*A),b.mn,x);
    double F=sq(u)+sq(max(0.,A*u-B))+sq(max(0.,H-K*u));
    // convex lower tangent test, valid for any trial u
    double dF=2*(u+A*max(0.,A*u-B)-K*max(0.,H-K*u));
    if(F+dF*((dF>0?b.mn:x)-u)>1.00000001)return -1.;
   }
   return min(1.,x);
 }
 double special(const Cell& a,int large){
   if(!large)return 0;
   double delta=0;
   for(double radius:{a.lo,a.hi})for(double x:{1.152,1.155})delta=max(delta,sqrt(sq(radius*c2-x)+sq(radius*sine(2*dh)-.154)+sq(.038)));
   if(delta>.331)throw runtime_error("endpoint chord");
   return length(delta+1.e-9);
 }
 void run(double lambda,bool detail,int large=1){
  using Mat=vector<vector<double>>;
  Mat dp(c[0].size(),vector<double>(c[1].size(),NEG));
  double maxedge=0;
  vector<vector<vector<int>>> paths(n+1);
  for(auto &a:c[0])for(auto &b:c[1]){
    double l=large?.15401:length(chord(a,b,cs));
    dp[a.j][b.j]=l*.5-lambda*dh*(a.lo-R*.70);
  }
  for(int i=1;i<n;i++){
   Mat ndp(c[i].size(),vector<double>(c[i+1].size(),NEG));
   paths[i].resize(c[i].size(),vector<int>(c[i+1].size(),-1));
   Mat across(c[i-1].size(),vector<double>(c[i+1].size()));
   for(auto &a:c[i-1])for(auto &q:c[i+1]){
    double len=chord(a,q,c2);
    across[a.j][q.j]=i>1+large&&i<n-1-large&&len<=.331?length(len):1.e5;
   }
   for(auto &b:c[i])for(auto &a:c[i-1]){
    double base=dp[a.j][b.j];if(base<NEG/2)continue;
    auto &p=left[i][b.j][a.j];
    if(p.xmax<b.mn)continue;
    for(auto &q:c[i+1]){
      auto &e=right[i][b.j][q.j];
      double x=maxx(b,p,e);if(x<0)continue;
      double edge=max(e.len,p.len);maxedge=max(maxedge,edge);
      double prev=p.len,post=e.len;
      if(large){
       if(i==1){prev=.15401;post=special(q,1);}
       if(i==2)prev=special(b,1);
       if(i==n-2)post=special(b,1);
       if(i==n-1){prev=special(a,1);post=.15401;}
      }
      double v=base+.5*min(prev+post,across[a.j][q.j])-lambda*dh*(b.lo-R*x);
      if(v>ndp[b.j][q.j]){
        ndp[b.j][q.j]=v;paths[i][b.j][q.j]=a.j;
      }
    }
   }
   dp.swap(ndp);
  }
  vector<int> pick(n+1);
  double upper=NEG;
  for(auto &b:c[n-1])for(auto&a:c[n]){
    double v=dp[b.j][a.j]+.5*(large?.15401:length(chord(b,a,cs)))+lambda*(pi*2/3)*(D*.5-R);
    if(v>upper){upper=v;pick[n-1]=b.j;pick[n]=a.j;}
  }
  cout<<setprecision(14)<<"bounds "<<large<<" "<<n<<" "<<h<<" "<<D<<" "<<lambda<<" "<<upper<<" "<<maxedge<<endl;
  if(detail&&upper>0){
    for(int j=n-1;j>=1;--j)pick[j-1]=paths[j][pick[j]][pick[j+1]];
    cout<<"control "<<lambda;
    for(int i=0;i<=n;i++)cout<<" "<<c[i][pick[i]].lo;
    cout<<endl;
  }
 }
};
int main(){
 for(int n:{22,24,26,28,30,32,34,36}){
   Grid g(n,.003,2.85);
   for(double l:{.9,1.1,1.3,1.5,1.7})g.run(l,l==1.5);
 }
 for(double d:{2.75,2.80,2.85}){
   Grid g(28,.0018,d);
   for(double l:{.9,1.15,1.4,1.65})g.run(l,l==1.4);
   g.run(1.4,false,0);
 }
}
