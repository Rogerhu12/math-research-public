// Coupled opposite-ball constraints on the level graph of the moving arms.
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
  if(n>=30&&(i==2||i==n-2)){L=1.197/c2;H=1.203/c2;}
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

 Grid(int n0,double width,double diam):D(diam),dh(pi*2/3/n0),h(width),cs(cosine(dh)),sn(sine(dh)),c2(cosine(2*dh)),n(n0),c(n+1){
   for(int i=0;i<=n;i++)c[i]=cells(i);
 }
 struct State{
  double q,g,m,M;
  array<double,5> val;
  int pred=-1;
 };
 using Row=vector<vector<State>>;
 vector<vector<State>> states(int i,double step){
  vector<vector<State>> out(c[i].size());
  double lim=D-2*R;
  for(auto &v:c[i]){
   double l=v.lo,u=v.hi;
   int k=int(ceil(1/(v.mn*step)))+1;
   if(i==1||i==n-1){
    double q=i==1?-sn/cs:sn/cs;
    out[v.j].push_back({q,.00001,.686*cs,.692*cs});
    continue;
   }
   if(n>=30&&(i==2||i==n-2)){
    double q=(i==2?-1:1)*sine(2*dh)/c2;
    out[v.j].push_back({q,.00001,.686*c2,.692*c2});
    continue;
   }
   // Same-height known point with ruling coordinate .170.
   double angle=min(i,n-i)*dh,co0=cosine(angle),si0=sine(angle);
   double dx=max({0.,l*co0-1.203,1.197-u*co0}),G=0;
   for(double r:{l,u})for(double x:{1.197,1.203})G=max(G,sq(r*co0-x)+sq(r*si0-.170));
   G+=1.e-8;
   if(2*R*.686*dx>G)continue;
   struct Lower{double H,K,B;};
   vector<Lower> planes;
   for(int j=-6;j<=6;j++){
    double a=disk(i+n+j),b=disk(i+n*3/2+j);
    double co=cosine(j*dh),si=sine(j*dh);
    planes.push_back({(sq(l+b*co)+sq(b*si)+sq(d)+sq(R)-sq(lim)-.00002)/(2*R*d),(u+b*co)/d,b*si/d});
    planes.push_back({(3*sq(R)-sq(u-a*co)-sq(a*si)-sq(d)-.00002)/(2*R*d),(u-a*co)/d,-a*si/d});
   }
   double g=step*.500001;
   for(int j=-k;j<=k;j++){
    double q=j*step,A=1+sq(max(0.,abs(q)-g)),m=v.mn-1.e-8,M=1/sqrt(A)+1.e-9;
    if(m>M)continue;
    for(auto [H0,K0,B]:planes){
      double H=H0-1.e-8,K=K0+B*q+abs(B)*g+1.e-8;
      if(H<=0 || (H<=1&&K>=H*sqrt(A)))continue;
      double F=A+K*K,E=F-A*H*H+1.e-8;
      if(E<0){M=-1.;break;}
      double u=H*K/F,t=sqrt(E)/F;
      if(H>1)m=max(m,u-t-1.e-8);
      if(K<H*sqrt(A))M=min(M,u+t+1.e-8);
      if(m>M)break;
    }
    if(m>M)continue;
    double V=sqrt(G)/R+1.e-8;
    double a=.686*co0-V,b=.692*co0+V;
    if(M<a||m>b)continue;
    M=min(M,b);m=max(m,a);
    double k1=min({m*(q-g),m*(q+g),M*(q-g),M*(q+g)}),k2=max({m*(q-g),m*(q+g),M*(q-g),M*(q+g)});
    double y=(i<n-i?-1:1)*.689*si0;
    if(k1>y+.003+V||k2<y-.003-V)continue;
    out[v.j].push_back({q,g,m,M});
   }
  }
  return out;
 }
 double special(const Cell& a){
   double delta=0;
   for(double radius:{a.lo,a.hi})for(double x:{1.152,1.155})delta=max(delta,sqrt(sq(radius*c2-x)+sq(radius*sine(2*dh)-.154)+sq(.038)));
   return length(delta+1.e-9);
 }
 // Test two touching-ball normals at once. Maximize x at the first one.
 double pairmax(const State&p,const State&q,double alo,double ahi,double blo,double bhi,double d2,double M,double L){
    double a=p.m,b=q.m;
    double A=1+sq(p.q),B=1+sq(q.q),C=cs*(1+p.q*q.q)+sn*(p.q-q.q);
    double w=.80*sq(R);
    double slack=d2+4*sq(R*(p.g+q.g))+1.e-8;
    for(int j=0;j<3;j++){
     double u=j==0?0:j==1?R*alo:-R*ahi,v=j==0?0:j==1?R*blo:-R*bhi;
     for(int k=0;k<2;k++){
      double t=k==0?M:a,s=clamp((w*C*t-v)/(w*B),b,L);
      double f=w*(A*t*t+B*s*s-2*C*t*s)+2*(u*t+v*s)-slack;
      if(f<=0)continue;
      double df=2*(w*(A*t-C*s)+u);
      if(f+df*((df>=0?a:M)-t)>1.e-9)return -1.;
      if(k==0&&df>1.e-8)M=min(M,t-(f-1.e-9)/df+1.e-8);
      if(M<a)return -1.;
     }
    }
    return M;
 }
 void run(double step,bool detail){
  const double la[5]={.4,.85,1.25,1.65,2.05};
  vector<Row> nodes(n+1);
  for(int i=1;i<n;i++)nodes[i]=states(i,step);
  for(auto &v:nodes[1])for(auto&p:v)for(int k=0;k<5;k++)p.val[k]=.15401-la[k]*dh*(1.197-R*.70);
  for(int i=1;i<n-1;i++){
   auto &S=nodes[i],&T=nodes[i+1];
   for(auto&v:T)for(auto&q:v)q.val.fill(NEG);
   for(auto&r:c[i])if(S[r.j].size())for(auto&s:c[i+1])if(T[s.j].size()){
    double dmax=chord(r,s,cs),d2=sq(dmax),W=d2/(2*R)+1.e-9;
    double len=i==1?special(s):i==n-2?special(r):length(dmax);
    struct Opt{State*v;double lo,hi,M;int j;};
    vector<Opt>B;
    for(auto&q:T[s.j]){
     double u=(q.q-q.g)*sn-cs,v=(q.q+q.g)*sn-cs;
     double lo=s.lo+min(u*r.lo,u*r.hi)-1.e-9,hi=s.hi+max(v*r.lo,v*r.hi)+1.e-9;
     double a=max(lo,-hi),M=q.M;
     if(a>0)M=min(M,W/a+1.e-8);
     if(M>=q.m)B.push_back({&q,lo,hi,M,0});
    }
    if(B.empty())continue;
    int k0=0;
    for(auto&p:S[r.j]){
     int prev=(k0++)*10000+r.j;
     if(p.val[0]<NEG/2)continue;
     double u=(p.q-p.g)*sn+cs,v=(p.q+p.g)*sn+cs;
     double lo=min(u*s.lo,u*s.hi)-r.hi-1.e-9,hi=max(v*s.lo,v*s.hi)-r.lo+1.e-9;
     double a=max(lo,-hi),M=p.M;
     if(a>0)M=min(M,W/a+1.e-8);
     if(M<p.m)continue;
     for(auto&e:B){
      auto&q=*e.v;
      double x=pairmax(p,q,lo,hi,e.lo,e.hi,d2,M,e.M);
      if(x<0)continue;
      double weight=dh*(r.lo-R*x);
      for(int k=0;k<5;k++){
       double t=p.val[k]+len-la[k]*weight;
       if(t>q.val[k]){q.val[k]=t;if(k==2)q.pred=prev;}
      }
     }
    }
   }
  }
  for(int k=0;k<5;k++){
   double z=NEG;int t=-1;
   for(auto&r:c[n-1]){
     int j=0;
     for(auto&p:nodes[n-1][r.j]){
       double v=p.val[k]+.15401-la[k]*dh*(r.lo-R*p.M)+la[k]*2*pi/3*(D/2-R);
       if(v>z){z=v;t=j*10000+r.j;}
       ++j;
     }
   }
   cout<<setprecision(14)<<"bounds "<<n<<" "<<h<<" "<<step<<" "<<D<<" "<<la[k]<<" "<<z<<endl;
   if(detail&&k==2&&z>0){
    cout<<"control "<<D;
    for(int i=n-1;i>=1;--i){
      int j=t%10000;
      auto&p=nodes[i][j][t/10000];
      cout<<" ("<<c[i][j].lo<<","<<p.q<<","<<p.m<<","<<p.M<<")";
      t=p.pred;
    }
    cout<<endl;
   }
  }
 }
};
int main(){
 for(int n:{22,24,26,28,30,32,34}){
   Grid g(n,.002,2.85);g.run(.036,n==26||n==30);
 }
 for(int n:{24,26,28,30}){
   Grid g(n,.0010,2.85);g.run(.023,true);
 }
}
