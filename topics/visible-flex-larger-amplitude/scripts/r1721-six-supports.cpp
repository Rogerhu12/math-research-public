// Coupled opposite-ball constraints on the level graph of the moving arms.
#include <bits/stdc++.h>
using namespace std;
const double pi=3.14159265358979323846,Z=.5,NEG=-1.e8;
double R,d;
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
  double L=a+sqrt(2*R*Z-Z*Z)-.00003,H=D-R-b+.00001;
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
   if(chord>.46){throw runtime_error("chord too long");}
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
  array<double,65> val;
  int low=0;
  int pred=-1;
  double reachlo=2,reachhi=-1;
 };
 using Row=vector<vector<State>>;
 vector<vector<State>> states(int i,double step){
  vector<vector<State>> out(c[i].size());
  double lim=D-2*R;
  for(auto &v:c[i]){
   double l=v.lo,u=v.hi;
   if(v.mn<.075)throw runtime_error("lower endpoint");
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
 // Propagate a containing interval for each reachable normal component.
 bool together(const State&p,const State&q,double alo,double ahi,double blo,double bhi,double d2,double& m,double&M,double& l,double&L){
    double A=1+sq(p.q),B=1+sq(q.q),C=cs*(1+p.q*q.q)+sn*(p.q-q.q);
    // Vertical projections eliminated by weighted arithmetic-geometric mean.
    for(double scale:{1.,.5,2.,.21,4.76}){
     double w=.88*sq(R),aA=w*A*scale,bB=w*B/scale,cC=w*C;
     double slack=d2+sq(R)*(scale+1/scale-2+(1/.12-1)*sq(p.g*sqrt(scale)+q.g/sqrt(scale)))+1.e-8;
     for(int j=0;j<3;j++){
      double u=j==0?0:j==1?R*alo:-R*ahi,v=j==0?0:j==1?R*blo:-R*bhi;
      auto cut=[&](double t,double s){
       double f=aA*t*t+bB*s*s-2*cC*t*s+2*(u*t+v*s)-slack;
       if(f<=0)return true;
       double da=2*(aA*t-cC*s+u),db=2*(bB*s-cC*t+v);
       double e=f+da*((da>0?m:M)-t)+db*((db>0?l:L)-s)-1.e-9;
       if(e>0)return false;
       if(da>1.e-8)M=min(M,m-e/da+1.e-8);
       if(da< -1.e-8)m=max(m,M-e/da-1.e-8);
       if(db>1.e-8)L=min(L,l-e/db+1.e-8);
       if(db< -1.e-8)l=max(l,L-e/db-1.e-8);
       return m<=M&&l<=L;
      };
      if(!cut(M,clamp((cC*M-v)/bB,l,L)))return false;
      if(!cut(m,clamp((cC*m-v)/bB,l,L)))return false;
      if(!cut(clamp((cC*L-u)/aA,m,M),L))return false;
      if(!cut(clamp((cC*l-u)/aA,m,M),l))return false;
     }
    }
    return true;
 }
 void run(double step){
  const int nh=n/2,sz=65;
  const double z0=1.09,hz=.0025;
  double diam=D-2*R;
  auto width=[&](int k){return z0+hz*k;};
  double maxlen=0;
  vector<Row> nodes(n+1);
  for(int i=1;i<=nh;i++)nodes[i]=states(i,step);
  for(auto &v:nodes[1])for(auto&p:v)p.val.fill(.15401);
  for(int i=1;i<nh;i++){
   double ca=cosine((i-nh/2)*dh),sa=sine((i-nh/2)*dh);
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
     if(p.val[sz-1]<NEG/2)continue;
     double u=(p.q-p.g)*sn+cs,v=(p.q+p.g)*sn+cs;
     double lo=min(u*s.lo,u*s.hi)-r.hi-1.e-9,hi=max(v*s.lo,v*s.hi)-r.lo+1.e-9;
     double a=max(lo,-hi),M=p.M;
     if(a>0)M=min(M,W/a+1.e-8);
     if(M<p.m)continue;
     for(auto&e:B){
      auto&q=*e.v;
      double m=p.m,x=M,l=q.m,L=e.M;
      if(!together(p,q,lo,hi,e.lo,e.hi,d2,m,x,l,L))continue;
      maxlen=max(maxlen,len);
      q.reachlo=min(q.reachlo,l);q.reachhi=max(q.reachhi,L);
      double cmax=ca-sa*p.q+abs(sa)*p.g;
      double widthlow=r.lo*ca-R*max(m*cmax,x*cmax)-1.e-8;
      int j=max(0,int((widthlow-z0)/hz));
      for(int k=j;k<sz;k++)q.val[k]=max(q.val[k],p.val[k]+len);
     }
    }
   }
   for(auto &v:T)for(auto&q:v)if(q.val[sz-1]>NEG/2){q.m=q.reachlo;q.M=q.reachhi;}
  }
  cout<<setprecision(14);
  double best=1.e6,chosen=0;
  for(int k=0;k<=40;k++){
    double la=.05*k,mx=NEG,qa=0,wa=0,wb=0;
    for(auto &vr:nodes[nh])for(auto&p:vr)for(auto&q:vr)if(abs(p.q+q.q)<1.e-6){
      double a=NEG,b=NEG,x=0,y=0;
      for(int j=0;j<sz;j++){
        double A=p.val[j]-la*(width(j)-diam*.5),B=q.val[j]-la*(width(j)-diam*.5);
        if(A>a){a=A;x=width(j);}
        if(B>b){b=B;y=width(j);}
      }
      if(a+b>mx){mx=a+b;qa=p.q;wa=x;wb=y;}
    }
    if(mx<best&&k%4==0)cout<<"trial "<<D<<" "<<la<<" "<<mx<<" "<<qa<<" "<<wa<<" "<<wb<<endl;
    if(mx<best){chosen=la;best=mx;}
  }
  cout<<"bounds "<<D<<" "<<R<<" "<<n<<" "<<h<<" "<<step<<" "<<best<<" "<<chosen<<" "<<maxlen<<endl;
 }
};
int main(){
 for(auto [r,D]:vector<pair<double,double>>{{.2893,2.89856},{.2883,2.893},{.2870,2.883},{.2856,2.87}}){
   R=r;d=Z-R;
   Grid g(24,.00135,D);g.run(.026);
 }
}
