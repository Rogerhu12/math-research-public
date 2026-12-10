// Four alternating sectors of one physical annulus. A floating point experiment.
#include <bits/stdc++.h>
using namespace std;
constexpr double pi=3.141592653589793, W=pi/4; double Amax=2.2079862430145489;
double par[]={3.9549875590567098,3.9537132754103332,3.9502265202761042,3.9291505808777227,4.50079043981198,5.7072105063568035,6.646860469338927,6.8138099860367403,7.3016682003783844,8.7359678549598012,9.4060926890619321,10.999235636492275,11.952519380123945,10.6,10.6};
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
struct Law{double X=0,v=0,r=1,p=-1,nu=0,k=0,a=0,g=0,b=0,sigma=0,a2=0;};
double extra=.54,post[10]={0.,3.24,3.01,2.87,2.72,2.57,2.48,2.38,2.3,2.23};
struct Field{double u,L,M,N;};
double tilt[9]{};
double steer(double x){
 if(x<=.06||x>=1.58)return 0.;
 x=(x-.06)/.19;int j=int(x);double u=x-j;
 return tilt[j]+(tilt[j+1]-tilt[j])*u*u*(3-2*u);
}

struct State{double X=0,u=0,x=0,w=0;};
struct Curv{double l=0,m=0,n=0;};
struct Run{
 int N,M,U,D;
 double delta=1e-8;
 vector<Law> ring,tab;
 vector<vector<Field>> rows;
 vector<State> rim;
 int side=1,mark=0; double minaxis=5,mini=0,minzero=3,hermite=0,wall=5,axgap=5;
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
  int K=24*N,I=18*N;
  vector<Law> raw(K+1);
  for(int i=1;i<=I;i++){
    double t=(i-.5)/I,a=Amax*t*t*t,da=3*Amax*t*t/I;
    auto [b,l]=rate(a);
    double dv=da/b,c=cos(a),s=sin(a),rm=raw[i-1].r-.5*c*dv,k=sqrt(b*s/rm);
    raw[i]=raw[i-1];raw[i].v+=dv;raw[i].r-=c*dv;raw[i].X+=da/sqrt(b*rm*s);raw[i].sigma+=k*dv;
    double f=double(i)/I,z=Amax*f*f*f;auto [B,Q]=rate(z);
    auto &w=raw[i];w.p=-cos(z);w.nu=sin(z);w.b=B;w.k=sqrt(w.nu*w.b/w.r);
    w.a=w.a2=-w.p*sqrt(B*w.r/w.nu);
    w.g=sqrt(B*w.r*w.nu)*(Q-w.p/w.nu+3*w.p/(B*w.r))/4;
    if(i%(K/M)==0)ring[i/(K/M)]=w;
  }
  auto e=raw[I];post[0]=e.k;
  double slope=2*e.k*(e.g-e.p*e.nu/e.r/e.k);
  auto val=[&](double u){
    double f=u*12;int j=min(7,int(f));double t=f-j;
    double P=post[j],Q=post[j+1],L=j?.5*(Q-post[j-1]):slope/12,R=.5*(post[j+2]-P);
    double H=3*(Q-P)-2*L-R,D=2*(P-Q)+L+R;
    double k=P+t*(L+t*(H+t*D)),dk=12*(L+t*(2*H+3*D*t));
    double a=.06,exp0=exp(-u/a),h=e.nu*(1+e.a*a*(1-exp0)),dh=e.nu*e.a*exp0;
    if(!(k>0&&h>0))throw runtime_error("nonpositive profile");
    return array<double,4>{k,dk,h,dh};
  };
  for(int i=I+1;i<=K;i++){
   double ds=extra/(K-I),u=ds*(i-I);
   auto [k,dk,h,dh]=val(u-.5*ds);
   auto q=raw[i-1];double dv=h*ds/k;
   auto &w=raw[i];
   w.v=q.v+dv;w.X=e.X+u;w.sigma=q.sigma+h*ds;
   w.p=q.p+k*k*(q.r+.5*q.p*dv)*dv;
   w.r=q.r+(q.p+.5*q.r*k*k*dv)*dv;
   auto [kn,dkn,hn,dhn]=val(u);
   w.nu=hn;w.k=kn;
   w.a=-w.p*w.r*w.k/hn;w.a2=dhn/hn;
   w.b=w.r*kn*kn/hn;w.g=w.p*hn/w.r/kn+.5*dkn/kn;
   if(i%(K/M)==0)ring[i/(K/M)]=w;
  }
  double X=ring.back().X;
  for(int j=1,i=1;j<=D;j++){
    double x=X*j/D;while(i<K&&raw[i].X<x)i++;
    double t=(x-raw[i-1].X)/(raw[i].X-raw[i-1].X);
    tab[j].g=raw[i-1].g*(1-t)+raw[i].g*t;tab[j].a=raw[i-1].a*(1-t)+raw[i].a*t;tab[j].a2=raw[i-1].a2*(1-t)+raw[i].a2*t;
  }
  tab[0]=tab[1];
 }
 array<double,3> coef(double X){
   double t=min(double(D-1),X*D/ring.back().X);int i=int(t);t-=i;
   return {tab[i].a*(1-t)+tab[i+1].a*t,tab[i].g*(1-t)+tab[i+1].g*t,tab[i].a2*(1-t)+tab[i+1].a2*t};
 }
 void insert(const State &a,const State &b,int &i,bool inv){
   if(!(b.X>a.X)){lost++;return;}
   while(i<=M && ring[i].X<=b.X){
     double t=(ring[i].X-a.X)/(b.X-a.X);
     if(t>=-1e-7){
       double u=a.u+t*(b.u-a.u),x=a.x+t*(b.x-a.x),w=a.w+t*(b.w-a.w);
       double l,m,n;
       if(inv){
         if(!(x+w>1e-5))throw runtime_error("goursat sign");
         l=2*x*w/(x+w);m=(x-w)/(x+w);n=2/(x+w);
       }else{
         if(!(1+x*w>1e-5))throw runtime_error("fan sign");
         l=2*x/(1+x*w);m=(x*w-1)/(1+x*w);n=2*w/(1+x*w);
       }
       if(side<0){u=2*W-u;m=-m;}
       if(u<0){u+=2*W;l=-l;m=-m;n=-n;}
       if(u>=2*W){u-=2*W;l=-l;m=-m;n=-n;}
       if(isfinite(l+m+n))rows[i].push_back({u,l,m,n});else throw runtime_error("nan");
     }i++;
   }
 }
 void fan(){
  double end=ring[M].X,eps=12*W/N/N,X0=W+eps;
  vector<State> left,right;
  if(X0>end)throw runtime_error("absent contact");
  for(int loop=0;loop<3;loop++){
    bool pass=loop==2;side=loop==1?-1:1;
    int I=pass?N:2*N;
    vector<double>B(N+1,1),Q(N+1,1),CP(N+1),PP(N+1);
    vector<State> prev(N+1);vector<int> row(N+1,1);
    double h=(end-X0)/N;
    auto edge=[&](const vector<State>&rim,double X){
      auto it=lower_bound(rim.begin(),rim.end(),X,[](auto v,double z){return v.X<z;});
      if(it==rim.begin())return 1.;
      if(it==rim.end())return rim.back().x;
      auto a=it[-1];return a.x+(it->x-a.x)*(X-a.X)/(it->X-a.X);
    };
    if(pass)for(int j=0;j<=N;j++) Q[j]=edge(right,X0+(j+.5)*h);
    double base=pass?W:0,glide=0;
    for(int i=0;i<=I;i++){
      double s=pass?h*i:(end-eps)*i*i/I/I, ds=pass?h:(end-eps)*(2*i+1)/I/I;
      double X=(pass?X0:eps)+s,u=base,C=1,P=pass?edge(left,X+.5*ds):side*steer(X+.5*ds);
      base-=ds*P;
      double lastQ=0,lastB=0;
      for(int j=0;j<=N;j++){
        double bx=(P+PP[j])/(C+CP[j]),bw=(Q[j]+lastQ)/(B[j]+lastB);
        if(!pass&&!j){bw=glide;bx=side*steer(X);}
        if(!pass&&!i&&j)bx=1;
        if(pass&&!j)bx=edge(left,X);
        if(pass&&!i)bw=edge(right,X);
        State here{X,u,bx,bw};
        if(i)insert(prev[j],here,row[j],pass);
        prev[j]=here;CP[j]=C;PP[j]=P;
        
        if(!pass&&j==N)(side==1?left:right).push_back(here);
        if(j==N||X>=end+1e-10&&pass)break;
        minjac=min(minjac,pass?bx+bw:1+bx*bw);
        lastQ=Q[j];lastB=B[j];double dt=pass?h:W*(2*j+1)/N/N;
        double S=0,T=0;
        for(int l=0;l<3;l++){
          double c=C+dt*S/2,p=P+dt*T/2;
          double b=B[j]+ds*(pass?S:-T)/2,q=Q[j]+ds*(pass?-T:S)/2;
          auto [a,g,a2]=coef(X+ds*C/2+dt*(pass?B[j]:Q[j])/2+ds*dt*S/4);
          S=pass?a*p*q-a2*c*b:a*p*b-a2*c*q;
          T=pass?g*(q*c-p*b):g*(c*b-p*q);
        }
        X+=dt*(pass?B[j]:Q[j]);u+=dt*(pass?Q[j]:B[j]);
        P+=dt*T;C+=dt*S;B[j]+=ds*(pass?S:-T);Q[j]+=ds*(pass?-T:S);
        if(!(C>0&&B[j]>0&&X>0&&isfinite(u+X+C+P+B[j]+Q[j])))throw runtime_error("singular characteristic chart");
      }
      if(!pass){
       double c0=eps+s;
       auto rate=[&](double x,double b){auto [a,g,a2]=coef(x);double p=side*steer(x);return a*p-a2*b+g*b*(1-p*b);};
       double k=rate(c0,glide);glide+=ds*rate(c0+ds/2,glide+ds*k/2);
      }
    }
  }
  for(int i=1;i<=M;i++){
   double X=ring[i].X;auto &v=rows[i];
   if(X<X0){
    v.push_back({X,1,0,1});v.push_back({2*W-X,1,0,1});
   }
   if(v.size()<2)throw runtime_error("missing ring");
   sort(v.begin(),v.end(),[](auto&a,auto&b){return a.u<b.u;});
   auto fst=v.front(),lst=v.back();
   v.insert(v.begin(),{lst.u-2*W,-lst.L,-lst.M,-lst.N});
   v.push_back({fst.u+2*W,-fst.L,-fst.M,-fst.N});
  }
 }
 Frame& point(int i,int j){return pts[(U+1)*i+j];}
 void develop(){
  vector<Curv> old(U+1);double dx=0,de=0,div=0,mt=0,nz=1,dotmin=1,lowest=0,maxpolar=0;
  for(int j=0;j<=U;j++){
    double u=2*W*j/U;V y{cos(u),sin(u),0};point(0,j)=Frame{y,y*(-1),{-sin(u),cos(u),0},{0,0,1}};
  }
  for(int i=1;i<=M;i++){
    auto &r=ring[i];auto &v=rows[i];sort(v.begin(),v.end(),[](const Field&a,const Field&b){return a.u<b.u;});
    if(v.size()<2)throw runtime_error("missing ring");
    Frame Y{{1-r.v,0,0},{-1,0,0},{0,cos(r.sigma),-sin(r.sigma)},{0,sin(r.sigma),cos(r.sigma)}};
    Curv last{};int h=1;
    for(int j=0;j<=U;j++){
     double u=2*W*j/U;while(h+1<(int)v.size()&&v[h].u<u)h++;
     Field L=v[h-1],R=v[h];double t=clamp((u-L.u)/max(1e-14,R.u-L.u),0.,1.);
     Curv b{-r.b*(L.L+t*(R.L-L.L)),r.k*(L.M+t*(R.M-L.M)),r.nu/r.r*(L.N+t*(R.N-L.N))};
     hermite=max(hermite,abs(b.l*b.n-b.m*b.m+r.k*r.k));
     double k=(abs(b.l+b.n)+hypot(b.l+b.n,2*r.k))/2;
     if(k>3.90)lp+=pow(k-3.90,4); if(!isfinite(k))throw runtime_error("invalid row");
     if(k>maxprincipal){maxprincipal=k;where[0]=u;where[1]=r.v;where[2]=b.l;where[3]=b.m;where[4]=b.n;where[5]=r.p;}
     Frame&F=point(i,j);F=point(i-1,j);double ds=r.v-ring[i-1].v;
     F.step(V{.5*(old[j].m+b.m),-.5*(old[j].l+b.l),0}*ds,{ds,0,0});
     old[j]=b;
     if(!j)Y=F;
     if(j)Y.step(V{r.r*(last.n+b.n)/2,-r.r*(last.m+b.m)/2,r.p}*(2*W/U),{0,2*W*r.r/U,0});
     last=b;
     dx=max(dx,(Y.P-F.P).norm());de=max(de,max({(Y.E-F.E).norm(),(Y.T-F.T).norm(),(Y.N-F.N).norm()}));
     nz=min(nz,F.N.z);lowest=min(lowest,F.P.z);
     dotmin=min(dotmin,F.P.x*F.T.y-F.P.y*F.T.x);
     maxpolar=max(maxpolar,abs(atan2(F.P.y,F.P.x)-u));
     if(j==U){auto &O=point(i,0);mt=max(mt,max({(F.P-act(O.P,1)).norm(),(F.E-act(O.E,1)).norm(),(F.N+act(O.N,1)).norm()}));}
     if(i>=M*3/4){
       V o=F.P-F.N*.2505;double rad=hypot(o.x,o.y);
       double d=1.00015-rad;if(o.z<-.30)d=.7495-hypot(rad-.25065,o.z+.30);
       wall=min(wall,d);
       if(j==0)axgap=min(axgap,sqrt(2*(F.P.dot(F.P)+F.P.z*F.P.z))-.501);
       if(!quiet&&i%max(1,M/40)==0&&j==U/2)
         cout<<setprecision(10)<<"tail "<<N<<" "<<r.v<<" "<<r.r<<" "<<r.p<<" "<<r.k<<" "<<b.l<<" "<<b.n<<" "<<F.N.z<<" "<<d<<" "<<maxprincipal<<endl;
     }
     if(i==M){
        if(F.P.z<point(M,mark).P.z)mark=j;
        for(double s:{.205,.2505}){
         V b=F.P+F.E*s;
         double q=s+sqrt(b.dot(b)+b.z*b.z);
         if(q<minaxis){minaxis=q;mini=u;}
        }
        minzero=min(minzero,F.N.z);
     }
     if(j>0&&j<U)div=max(div,abs((F.P-point(i,j-1).P).norm()/(2*W*r.r/U)-1));
    }
  }
  if(quiet)return;auto &p=point(M,mark);auto&r=ring[M];
  cout<<setprecision(13)<<"clear "<<N<<" "<<extra<<" "<<wall<<" "<<axgap<<endl;
  cout<<setprecision(14)<<"control "<<N<<" mark "<<2*W*mark/U<<" axis "<<minaxis/.2505<<" angle "<<mini<<" Nz "<<minzero<<" frame "<<mt<<" gauss "<<hermite<<endl;
  for(int j=0;j<=U;j+=max(1,U/24)){
    auto &F=point(M,j);
    cout<<"lip "<<N<<" "<<2*W*j/U;
    for(V a:{F.P,F.E,F.T,F.N})cout<<" "<<a.x<<" "<<a.y<<" "<<a.z;
    cout<<" "<<old[j].l<<" "<<old[j].m<<" "<<old[j].n<<endl;
  }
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
   for(int k=0;k<4;k++)rest.push_back({act(F.P,k),act(F.N,k)*((k%2==0)==(k<4)?1.:-1.),i==M?act(F.E,k):V{},i,j,k});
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
using H=array<double,9>;
void setup(H p){for(int j=0;j<9;j++)post[1+j]=p[j];}
double eval(H p,int n,bool report=false){
 setup(p);
 try{
   Run r(n);r.quiet=!report;r.metric();r.fan();r.develop();
   double z=r.maxprincipal+1.50*pow(r.lp/(r.M*r.U),.25)+27*max(0.,-r.wall)+.9*max(0.,.107-r.ring.back().v+.39778);
   if(!isfinite(z)||r.minjac<.002)return 300;
   return z;
 }catch(...){return 300;}
}
int main(){
 H p;for(int j=0;j<9;j++)p[j]=post[j+1];
 mt19937_64 gen(10608743);
 auto toss=[&](){return uniform_real_distribution<double>(0,1)(gen);};
 for(auto [n,k,e]:vector<tuple<int,int,double>>{{96,1300,.28},{96,1600,.43},{120,1700,.54},{192,840,.61}}){
   extra=e;double c=eval(p,n,true),best=c;H keep=p;
   for(int i=0;i<k;i++){
     double cool=1.-double(i)/k;
     int j=int(toss()*min(9,int(12*e)+2)),span=1+int(toss()*4.2);
     double amp=(toss()-.5)*(.4*cool+.016)*sqrt(95./n);
     H w=p;for(int t=j;t<min(9,j+span);t++)w[t]=clamp(p[t]+amp,.75,3.984);
     double z=eval(w,n);
     if(z<c || toss()<exp((c-z)/(.012*cool*95./n))){p=w;c=z;if(c<best){best=c;keep=p;}}
   }
   p=keep;
   cout<<setprecision(17)<<"candidate "<<n<<" "<<e<<" "<<best;
   for(auto z:p)cout<<" "<<z;cout<<endl;
   eval(p,n*2,true);
 }
 setup(p);
 for(int n:{672,1344,2688}){try{Run(n).run();}catch(exception&e){cout<<"failed "<<e.what()<<endl;}}
}
