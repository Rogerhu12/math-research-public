// Four alternating sectors of one physical annulus. A floating point experiment.
#include <bits/stdc++.h>
using namespace std;
constexpr double pi=3.141592653589793, W=pi/4; double Amax=2.2568432223725354;
double par[]={3.7707072446339414,3.5592795032878199,3.4649405005080696,3.757691485756816,4.4427601509527319,5.1857312309156711,6.1875848203021615,7.0480268757976523,7.5896953387148454,8.4368471099572524,9.9905319112572109,11.590193774575576,13.705139736776642,10.6,10.6};
struct V{
 double x=0,y=0,z=0;
 V operator+(V b)const{return{x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return{x-b.x,y-b.y,z-b.z};}
 V operator*(double b)const{return{x*b,y*b,z*b};}
 double dot(V b)const{return x*b.x+y*b.y+z*b.z;}
 double norm()const{return sqrt(dot(*this));}
};
struct Frame{
 V P,E,T,N;
 V proj(V w)const{return E*w.x+T*w.y+N*w.z;}
 void step(V rotation,V move){
  double theta=rotation.norm();
  if(theta<1e-15){P=P+proj(move);return;}
  V w=rotation*(1/theta);
  auto act=[&](V v,double t){
    V c={w.y*v.z-w.z*v.y,w.z*v.x-w.x*v.z,w.x*v.y-w.y*v.x};
    return proj(v*cos(t)+w*(w.dot(v)*(1-cos(t)))+c*sin(t));
  };
  P=P+act(move,theta/2);
  V e=act({1,0,0},theta),f=act({0,1,0},theta),g=act({0,0,1},theta);
  E=e;T=f;N=g;
 }
};
struct Law{double X=0,v=0,r=1,p=-1,nu=0,k=0,a=0,g=0,b=0,sigma=0;};
struct Field{double u,x,w;};
struct State{double X=0,u=0,x=0,w=0;};
struct Curv{double l=0,m=0,n=0;};
struct Run{
 int N,M,U,D;
 double delta=1e-8;
 vector<Law> ring,tab;
 vector<vector<Field>> rows;
 vector<State> rim;
 vector<Frame> pts;
 vector<double> cc;
 bool quiet=false; double lp=0; int lost=0;double maxprincipal=0,where[6]={},minjac=1,seam=0,terr=0;
 Run(int n):N(n),M(n/2),U(n/2),D(12*n),ring(M+1),tab(D+1),rows(M+1),pts((M+1)*(U+1)),cc(2*M+1){}
 pair<double,double> rate(double a){
  double q=5*a; int j=int(q); double t=q-j,L=par[j],R=par[j+1];
  double b=(R-par[max(0,j-1)])/2,g=(par[j+2]-L)/2;
  double h=3*(R-L)-2*b-g,d=2*(L-R)+b+g;
  double P=L+t*(b+t*(h+t*d)),Q=5*(b+t*(2*h+3*d*t));
  return {P*cbrt(a/(a+delta)),Q/P+delta/(3*a*(a+delta))};
 }
 void metric(){
  int K=24*N;
  vector<Law> raw(K+1);
  for(int i=1;i<=K;i++){
    double t=(i-.5)/K,a=Amax*t*t*t,da=3*Amax*t*t/K;
    auto [b,l]=rate(a);
    double dv=da/b,c=cos(a),s=sin(a),rm=raw[i-1].r-.5*c*dv,k=sqrt(b*s/rm);
    raw[i]=raw[i-1];raw[i].v+=dv;raw[i].r-=c*dv;raw[i].X+=da/sqrt(b*rm*s);raw[i].sigma+=k*dv;
    double f=double(i)/K,z=Amax*f*f*f;auto [B,Q]=rate(z);
    auto &w=raw[i];w.p=-cos(z);w.nu=sin(z);w.b=B;w.k=sqrt(w.nu*w.b/w.r);
    w.a=-w.p*sqrt(B*w.r/w.nu);
    w.g=sqrt(B*w.r*w.nu)*(Q-w.p/w.nu+3*w.p/(B*w.r))/4;
    if(i%(K/M)==0)ring[i/(K/M)]=w;
  }
  double X=ring.back().X;
  for(int j=1,i=1;j<=D;j++){
    double x=X*j/D;while(i<K&&raw[i].X<x)i++;
    double t=(x-raw[i-1].X)/(raw[i].X-raw[i-1].X);
    tab[j].g=raw[i-1].g*(1-t)+raw[i].g*t;tab[j].a=raw[i-1].a*(1-t)+raw[i].a*t;
  }
  tab[0]=tab[1];
 }
 pair<double,double> coef(double X){
   double t=min(double(D-1),X*D/ring.back().X);int i=int(t);t-=i;
   return {tab[i].a*(1-t)+tab[i+1].a*t,tab[i].g*(1-t)+tab[i+1].g*t};
 }
 void insert(const State &a,const State &b,int &i,bool inv){
   if(!(b.X>a.X)){lost++;return;}
   while(i<=M && ring[i].X<=b.X){
     double t=(ring[i].X-a.X)/(b.X-a.X);
     if(t>=-1e-7){
       double u=a.u+t*(b.u-a.u),x=a.x+t*(b.x-a.x),w=a.w+t*(b.w-a.w);
       if(inv)w=1/w;
       if(u>W && inv){u=2*W-u; double z=x;x=1/w;w=1/z;}
       if(u>=0&&u<=W&&isfinite(x+w)){rows[i].push_back({u,x,w});}
     }i++;
   }
 }
 void fan(){
  double end=ring[M].X,eps=12*W/N/N,X0=W+eps;
  vector<State> diag,rim;
  if(X0>end)throw runtime_error("absent contact");
  for(int pass=0;pass<2;pass++){
    int I=pass?N:2*N;
    vector<double>B(N+1,1),Q(N+1,1),CP(N+1),PP(N+1);
    vector<State> prev(N+1);vector<int> row(N+1,1);
    double h=(end-X0)/N;
    auto edge=[&](double X){
      auto it=lower_bound(rim.begin(),rim.end(),X,[](auto v,double z){return v.X<z;});
      if(it==rim.begin())return 1.;
      if(it==rim.end())return rim.back().x;
      auto a=it[-1];return a.x+(it->x-a.x)*(X-a.X)/(it->X-a.X);
    };
    if(pass)for(int j=0;j<=N;j++) Q[j]=edge(X0+(j+.5)*h);
    double base=W;
    for(int i=0;i<=I;i++){
      double s=pass?h*i:(end-eps)*i*i/I/I, ds=pass?h:(end-eps)*(2*i+1)/I/I;
      double X=(pass?X0:eps)+s,u=pass?base:0,C=1,P=pass?edge(X+.5*ds):0;
      if(pass)base-=ds*P;
      double lastQ=0,lastB=0;
      for(int j=0;j<=N;j++){
        double bx=(P+PP[j])/(C+CP[j]),bw=(Q[j]+lastQ)/(B[j]+lastB);
        if(!pass&&!j)bw=0;
        if(!pass&&!i&&j)bx=1;
        if(pass&&!j)bx=edge(X);
        if(pass&&!i)bw=edge(X);
        State here{X,u,bx,bw};
        if(i)insert(prev[j],here,row[j],pass);
        prev[j]=here;CP[j]=C;PP[j]=P;
        if(pass&&i==j){terr=max(terr,abs(u-W));seam=max(seam,abs(bx-bw));}
        if(!pass&&j==N)rim.push_back(here);
        if(j==N||X>=end+1e-10&&pass)break;
        minjac=min(minjac,pass?bx+bw:1+bx*bw);
        lastQ=Q[j];lastB=B[j];double dt=pass?h:W*(2*j+1)/N/N;
        double S=0,T=0;
        for(int l=0;l<3;l++){
          double c=C+dt*S/2,p=P+dt*T/2;
          double b=B[j]+ds*(pass?S:-T)/2,q=Q[j]+ds*(pass?-T:S)/2;
          auto [a,g]=coef(X+ds*C/2+dt*(pass?B[j]:Q[j])/2+ds*dt*S/4);
          S=pass?a*(p*q-c*b):a*(p*b-c*q);
          T=pass?g*(q*c-p*b):g*(c*b-p*q);
        }
        X+=dt*(pass?B[j]:Q[j]);u+=dt*(pass?Q[j]:B[j]);
        P+=dt*T;C+=dt*S;B[j]+=ds*(pass?S:-T);Q[j]+=ds*(pass?-T:S);
        if(!(C>0&&B[j]>0&&X>0&&isfinite(u+X+C+P+B[j]+Q[j])))throw runtime_error("singular characteristic chart");
      }
    }
    if(!pass){
      this->rim=rim;
      for(int i=1;i<=M;i++){
        double X=ring[i].X;
        rows[i].push_back({0,0,0});
        if(X<X0){rows[i].push_back({X,1,1});rows[i].push_back({W,1,1});}
      }
    }
  }
 }
 Frame& point(int i,int j){return pts[(U+1)*i+j];}
 void develop(){
  vector<Curv> old(U+1);double dx=0,de=0,div=0,mt=0,nz=1,dotmin=1,lowest=0,maxpolar=0;
  for(int j=0;j<=U;j++){
    double u=W*j/U;V y{cos(u),sin(u),0};point(0,j)=Frame{y,y*(-1),{-sin(u),cos(u),0},{0,0,1}};
  }
  for(int i=1;i<=M;i++){
    auto &r=ring[i];auto &v=rows[i];sort(v.begin(),v.end(),[](const Field&a,const Field&b){return a.u<b.u;});
    if(v.size()<2)throw runtime_error("missing ring");
    Frame Y{{1-r.v,0,0},{-1,0,0},{0,cos(r.sigma),-sin(r.sigma)},{0,sin(r.sigma),cos(r.sigma)}};
    Curv last{};int h=1;
    for(int j=0;j<=U;j++){
     double u=W*j/U;while(h+1<(int)v.size()&&v[h].u<u)h++;
     Field L=v[h-1],R=v[h];double t=clamp((u-L.u)/max(1e-14,R.u-L.u),0.,1.);
     double x=L.x+t*(R.x-L.x),w=L.w+t*(R.w-L.w);
     if(!j)x=w=0;
     if(j==U){if(r.X<rim.front().X)x=w=1;else{x=(x+1/w)/2;w=1/x;}}
     double s=1+x*w;
     Curv b{-2*r.b*x/s,r.k*(x*w-1)/s,2*r.nu*w/r.r/s};
     double k=(abs(b.l+b.n)+hypot(b.l+b.n,2*r.k))/2;
     if(k>3.90)lp+=pow(k-3.90,4); if(!isfinite(k))throw runtime_error("invalid row");
     if(k>maxprincipal){maxprincipal=k;where[0]=u;where[1]=r.v;where[2]=b.l;where[3]=b.m;where[4]=b.n;where[5]=r.p;}
     Frame&F=point(i,j);F=point(i-1,j);double ds=r.v-ring[i-1].v;
     F.step(V{.5*(old[j].m+b.m),-.5*(old[j].l+b.l),0}*ds,{ds,0,0});
     old[j]=b;
     if(j)Y.step(V{r.r*(last.n+b.n)/2,-r.r*(last.m+b.m)/2,r.p}*(W/U),{0,W*r.r/U,0});
     last=b;
     dx=max(dx,(Y.P-F.P).norm());de=max(de,max({(Y.E-F.E).norm(),(Y.T-F.T).norm(),(Y.N-F.N).norm()}));
     nz=min(nz,F.N.z);lowest=min(lowest,F.P.z);
     dotmin=min(dotmin,F.P.x*F.T.y-F.P.y*F.T.x);
     maxpolar=max(maxpolar,abs(atan2(F.P.y,F.P.x)-u));
     if(j==U)mt=max(mt,abs(F.P.x-F.P.y));
     if(j>0&&j<U)div=max(div,abs((F.P-point(i,j-1).P).norm()/(W*r.r/U)-1));
    }
  }
  if(quiet)return;auto &p=point(M,U);auto &r=ring[M];
  double X0=0,Y0=0,S=0;
  for(int j=0;j<=U;j++){
   double angle=W*j/U,wt=8*W/U*pow(r.r,2)*((j==0||j==U)?.5:1.);
   X0+=old[j].n*sin(2*angle)*wt;
   Y0+=old[j].m*cos(2*angle)*wt;
   S+=old[j].n*wt/r.r/2;
  }
  cout<<setprecision(12)<<"moment "<<N<<" X0 "<<X0<<" Y0 "<<Y0<<" J "<<S<<" axis "<<(1-r.v)/.2505<<" b "<<r.b<<" alpha "<<Amax<<endl;
  cout<<setprecision(12)<<"physical "<<N<<" V "<<r.v<<" X "<<r.X<<" p "<<r.p<<" r "<<r.r<<" tau "<<r.sigma<<" Z "<<-p.P.z<<" A "<<hypot(p.P.x,p.P.y)<<" Et "<<p.E.z<<" Nz "<<p.N.z<<endl;
  cout<<"fields "<<N<<" rjac "<<minjac<<" maxk "<<maxprincipal<<" at";for(double y:where)cout<<" "<<y;cout<<" minNz "<<nz<<" orient "<<dotmin<<" low "<<lowest<<" polar "<<maxpolar<<endl;
  cout<<"errors "<<N<<" dX "<<dx<<" dframe "<<de<<" diag "<<seam<<" du "<<terr<<" align "<<mt<<" edge "<<div<<" missed "<<lost<<endl;
 }

 struct Sample{V P,N,E;int i,j,k;};
 V act(V a,int k){
   if(k>=4){a.y=-a.y;a.z=-a.z;}
   for(int i=0;i<k%4;i++){double x=a.x;a.x=-a.y;a.y=x;a.z=-a.z;}
   return a;
 }
 void pairs(){
  vector<Sample> front,rest,shell;
  int stride=max(1,M/48);
  for(int i=0;i<=M;i+=stride)for(int j=0;j<=U;j+=stride){
   Frame F=point(i,j);
   front.push_back({F.P,F.N,i==M?F.E:V{},i,j,0});
   for(int k=0;k<8;k++)rest.push_back({act(F.P,k),act(F.N,k)*((k%2==0)==(k<4)?1.:-1.),i==M?act(F.E,k):V{},i,j,k});
  }
  // The comparison shell uses the deeper independent lower elbow, no capping of the moving hole.
  for(int l=0;l<192;l++){
   double u=2*pi*l/192;V e{cos(u),sin(u),0},z{0,0,1};
   for(int j=0;j<=32;j++){
    double t=pi/2*j/32;
    for(int s:{-1,1}){
     V n=e*sin(t)+z*(s*cos(t));
     V p=e*(s==1?1.0001:.25065)+z*(s==1?-.25055:-.30)+n*(s==1?.25055:1.0);
     shell.push_back({p,n,{},j,s,l});
    }
   }
   for(int j=1;j<12;j++)shell.push_back({e*1.25065+z*(-.25055-(.30-.25055)*j/12),e,{},j,0,l});
   for(int j=0;j<24;j++)shell.push_back({e*(.25065*j/24)+z*(-1.30),z*(-1),{},j,-2,l});
  }
  auto check=[&](string label,vector<Sample>&second,bool flip){
   double best[4]={5,5,5,5};Sample a[4],b[4];double dd[4]={.02,.08,.16,.32};
   for(auto&P:front)for(auto&Q:second){
    V c=Q.P-P.P;double d=c.dot(c);if(d<.0004||d>4)continue;
    double h=c.dot(P.N),s=max(0.,c.dot(P.E)),t=h*h+s*s;
    if(flip)t=max(t,pow(c.dot(Q.N),2));
    for(int j=0;j<4;j++)if(d>=dd[j]*dd[j]&&d*d<4*best[j]*best[j]*t){
       best[j]=d/(2*sqrt(t));a[j]=P;b[j]=Q;
    }
   }
   for(int j=0;j<4;j++)cout<<"chord "<<N<<" "<<label<<" "<<dd[j]<<" "<<best[j]<<" "<<a[j].i<<" "<<a[j].j<<" "<<b[j].i<<" "<<b[j].j<<" "<<b[j].k<<endl;
  };
  check("self",rest,false);check("rigid",shell,true);
 }
 void run(){metric();fan();develop();pairs();}
};
using H=array<double,14>;
void setup(H p){for(int i=0;i<13;i++)par[i]=p[i];Amax=p[13];}
double eval(H p,int n,bool report=false){
 setup(p);
 try{
   Run r(n);r.quiet=!report;r.metric();r.fan();r.develop();auto &pt=r.point(r.M,r.U);
   double Z=-pt.P.z,err=130*(r.ring.back().v+2.4*max(0.,.2510-Z))+7*max(0.,r.maxprincipal-3.954)+.35*pow(r.lp/(r.M*r.U),.25);
   if(!isfinite(err)||r.minjac<.05)return 100;
   return err;
 }catch(...){return 100;}
}
int main(){
 H p;for(int j=0;j<13;j++)p[j]=par[j];p[13]=Amax;
 for(int n:{960,1664,2944})eval(p,n,true);
 p[13]=2.157;
 mt19937_64 gen(9257662);
 auto toss=[&](){return uniform_real_distribution<double>(0,1)(gen);};
 for(auto [n,k]:vector<pair<int,int>>{{84,6000},{136,3200},{204,1700},{288,820}}){
   double c=eval(p,n),best=c;H keep=p;
   for(int i=0;i<k;i++){
     double cool=1.-double(i)/k;
     int j=toss()<.125?13:int(toss()*13),span=1+int(toss()*2.4);
     double amp=(toss()-.5)*(.45*cool+.028)*sqrt(70./n);
     H w=p;
     if(j==13) w[13]=clamp(p[13]+amp*.1,1.72,2.32);
     else for(int t=j;t<min(13,j+span);t++)w[t]=clamp(p[t]+amp,1.7,14.);
     double z=eval(w,n);
     if(z<c || toss()<exp((c-z)/(.027*cool*90./n))){p=w;c=z;if(c<best){best=c;keep=p;}}
   }
   p=keep;
   cout<<setprecision(17)<<"candidate "<<n<<" "<<best;
   for(auto z:p)cout<<" "<<z;cout<<endl;
   eval(p,n*2,true);
 }
 setup(p);
 for(int n:{672,1344,2688,4032})Run(n).run();
}
