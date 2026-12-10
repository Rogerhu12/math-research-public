"""Emit the C++ source for one of the R1661 runs on stdout.

Usage: python3 r1661-select.py 6 > four.cpp
Experiment 3 is the canonical optimizer source. Experiments 4-7 use its
selected coefficients. The first two preserve superseded experiments.
"""
from pathlib import Path
import sys

source = Path(__file__).with_name("r1661-four-sectors.cpp").read_text().splitlines(keepends=True)
case = int(sys.argv[1])
if case not in range(1,8):
    raise SystemExit("choose an experiment from 1 to 7")
if case == 1:
    source[232:268] = r'''int main(){for(int n:{384,768,1536,3072})Run(n).run();}
'''.splitlines(keepends=True)
    source[213:215] = r'''   for(int j=1;j<12;j++)shell.push_back({e*1.2555+z*(-.2545-(.78-.509)*j/12),e,{},j,0,l});
   for(int j=0;j<24;j++)shell.push_back({e*(1.001*j/24)+z*(-.78),z*(-1),{},j,-2,l});
'''.splitlines(keepends=True)
    source[209:210] = r'''     V p=e*1.001+z*(-.39+s*(.39-.2545))+n*.2545;
'''.splitlines(keepends=True)
    source[182:183] = r'''  auto &p=point(M,U);auto &r=ring[M];
'''.splitlines(keepends=True)
    source[167:168] = r'''     if(!isfinite(k))throw runtime_error("invalid row");
'''.splitlines(keepends=True)
    source[147:147] = r''' static double w_before(const State&p){return p.w;}
'''.splitlines(keepends=True)
    source[146:146] = r'''  if(rim.empty()||rim.back().X<end)throw runtime_error("missing contact trace");
  double X0=rim[0].X;
  for(int i=1;i<=M;i++){
    double X=ring[i].X;
    if(X<=eps){rows[i].push_back({0,0,0});rows[i].push_back({X,1,1});}
    else rows[i].push_back({0,0,0});
    if(X<X0)rows[i].push_back({W,1,1});
  }
  vector<double> xin(N+1),uin(N+1);
  h=(end-X0)/N;
  for(int i=0,k=1;i<=N;i++){
    double X=X0+i*h;
    while(k+1<(int)rim.size()&&rim[k].X<X)k++;
    State a=rim[k-1],b=rim[k];double t=(X-a.X)/(b.X-a.X);
    xin[i]=a.x+(b.x-a.x)*t;uin[i]=a.u+(b.u-a.u)*t;
  }
  xin[0]=1;uin[0]=W; w=xin;B.assign(N+1,1);row.assign(N+1,1);
  for(int i=0;i<=N;i++){
   double C=1,x=xin[i],X=X0+i*h,u=uin[i]; State last{};
   for(int j=0;j<=N;j++){
    State here{X,u,x,w[j]};
    if(j>0)insert(last,here,row[i],true);
    last=here;
    if(i==j){terr=max(terr,abs(u-W));seam=max(seam,abs(x-w[j]));}
    if(X>=end)break;
    auto [a,g]=coef(X);double y=a*(1-x*w[j]),e=g*(w[j]-x),d=B[j];
    minjac=min(minjac,x+w[j]);
    w[j]+=h*C*(-e+w[j]*y);B[j]*=exp(-h*C*y);
    X+=h*d;u+=h*here.w*d;x+=h*d*(e+x*y);C*=exp(-h*d*y);
    if(!isfinite(X+u+x+C))throw runtime_error("unbounded interaction");
   }
  }
'''.splitlines(keepends=True)
    source[89:145] = r'''  double end=ring[M].X,h=W/N,eps=2*h;
  vector<double>B(N+1,1),w(N+1,1);
  vector<State> prev(N+1);vector<int> row(N+1,1);
  for(int i=0;i<6*N;i++){
   double C=1,x=0,X=eps+i*h,u=0;
   if(X>=end+3*h)break;
   for(int j=0;j<=N;j++){
    State here{X,u,x,w[j]};
    if(i>0)insert(prev[j],here,row[j],false);
    prev[j]=here;
    if(j==N){rim.push_back(here);break;}
    auto [a,g]=coef(X);
    double r=a*(x-w[j]),s=g*(1-x*w[j]),d=B[j];
    minjac=min(minjac,1+x*w[j]);
    w[j]+=h*C*(r+w[j]*s);B[j]*=exp(-h*C*s);
    X+=h*w_before(here)*d;u+=h*d;x+=h*d*(s-x*r);C*=exp(h*d*r);
    if(!isfinite(X+u+x+C))throw runtime_error("unbounded fan");
   }
'''.splitlines(keepends=True)
    source[51:52] = r'''  int K=128*N;
'''.splitlines(keepends=True)
    source[41:43] = r''' int lost=0;double maxprincipal=0,where[6]={},minjac=1,seam=0,terr=0;
 Run(int n):N(n),M(n/4),U(n/4),D(64*n),ring(M+1),tab(D+1),rows(M+1),pts((M+1)*(U+1)),cc(2*M+1){}
'''.splitlines(keepends=True)
    source[3:5] = r'''constexpr double pi=3.141592653589793, W=pi/4, Amax=2.0479336569662214;
constexpr double par[]={2.5243227863579345,2.5713699566042716,2.6355373825070463,3.269001105655815,4.131050192435909,4.791798512470405,5.856785369853901,6.93916366118488,7.537264094742575,8.545082596029486,9.97885908601406,11.576321860965468,10.61038338670956};
'''.splitlines(keepends=True)
if case == 2:
    source[248:249] = r''' for(auto [n,k]:vector<pair<int,int>>{{72,2600},{124,1400},{192,750},{288,240}}){
'''.splitlines(keepends=True)
    source[246:247] = r''' mt19937_64 gen(712630571);
'''.splitlines(keepends=True)
    source[238:239] = r'''   double Z=-pt.P.z,err=r.maxprincipal+.75*pow(r.lp/(r.M*r.U),.25)+45*max(0.,.2548-Z)+35*max(0.,r.ring.back().v-.521);
'''.splitlines(keepends=True)
    source[213:215] = r'''   for(int j=1;j<12;j++)shell.push_back({e*1.2555+z*(-.2545-(.78-.509)*j/12),e,{},j,0,l});
   for(int j=0;j<24;j++)shell.push_back({e*(1.001*j/24)+z*(-.78),z*(-1),{},j,-2,l});
'''.splitlines(keepends=True)
    source[209:210] = r'''     V p=e*1.001+z*(-.39+s*(.39-.2545))+n*.2545;
'''.splitlines(keepends=True)
    source[133:134] = r'''        P+=dt*T;C+=dt*S;B[j]+=ds*(pass?S:-T);Q[j]+=ds*(pass?T:S);
'''.splitlines(keepends=True)
    source[127:128] = r'''          double b=B[j]+ds*(pass?S:-T)/2,q=Q[j]+ds*(pass?T:S)/2;
'''.splitlines(keepends=True)
if case == 4:
    source[268:268] = r'''int main(){
 for(int n:{1024,2048,3072}){
   Run r(n);r.run();if(n==3072)sweep(r);
 }
}
'''.splitlines(keepends=True)
    source[265:267] = r''' test(r,best,true);
'''.splitlines(keepends=True)
    source[260:264] = r'''   x[9]=x[7]=tan(x[5]);x[10]=x[8]=tan(x[6]);
   double z=test(r,x);
   for(int step=0;step<350;step++){
     Input y=x;
     double scl=.36*exp(-step/84.),q=(unif()-.5)*scl;
     int a=int(unif()*14);
     if(a<11)y[a]+=q;
     else if(a<13){
        int b=a-11;y[5+b]+=q;y[7+b]+=q;y[9+b]+=q;
     }else{y[3]+=q;y[4]-=q;}
     if(abs(y[1])<.22||abs(y[1])>pi+.05)continue;
     double w=test(r,y);
     if(w>z){x=y;z=w;}
   }
   if(z>score){score=z;best=x;}
'''.splitlines(keepends=True)
    source[243:259] = r'''double error(double t,double L){
 return hypot(L-sin(t),1-cos(t));
}
double test(Run&r,const Input&v,bool show=false){
 auto P=at(r,v[0]),Q=at(r,v[0]+v[1]),M=at(r,v[0]+v[2]),O=at(r,v[0]+v[1]+v[2]);
 V p1=P.E*cos(v[3])+P.T*sin(v[3]),p2=Q.E*cos(v[4])+Q.T*sin(v[4]);
 V m1=M.E*cos(v[3])+M.T*sin(v[3]),m2=O.E*cos(v[4])+O.T*sin(v[4]);
 double t=v[5],u=v[6];if(min(t,u)<0||max(t,u)>2.4)return -10;
 double pmin=tan(t/2),qmin=tan(u/2);
 double l=max(pmin,v[7]),k=max(qmin,v[8]),j=max(pmin,v[9]),h=max(qmin,v[10]);
 double d=((P.P-Q.P+p1*l-p2*k).norm()+error(t,l)+error(u,k))/2;
 double b=((M.P-O.P+m1*j-m2*h).norm()-error(t,j)-error(u,h))/2;
 if(show){
   cout<<"trial "<<r.N<<" "<<d<<" "<<b<<" "<<b-asin(min(1.,d));
   for(auto w:v)cout<<" "<<w;cout<<endl;
 }
 return b-asin(min(1.,d))-4*max(0.,d-1)-max(0.,.2-t-u)-max(0.,.2-d);
}
void sweep(Run&r){
 mt19937_64 gen(583833751);
 auto unif=[&](){return uniform_real_distribution<double>(0,1)(gen);};
 Input best{};double score=-100;
 for(int i=0;i<30000;i++){
   Input x{};x[0]=W*unif();x[1]=.2+unif()*(pi-.2);x[2]=(unif()-.5)*pi;
   x[3]=unif()*2*pi;x[4]=unif()*2*pi;x[5]=unif()*1.15;x[6]=unif()*1.15;
   if(i%3==0){x[0]=0;x[1]=pi/2;x[2]=pi/4;}
   if(i%2==0){
    auto P=at(r,x[0]),Q=at(r,x[0]+x[1]);auto D=Q.P-P.P;
    x[3]=atan2(P.T.dot(D),P.E.dot(D));x[4]=atan2(-Q.T.dot(D),-Q.E.dot(D));
'''.splitlines(keepends=True)
    source[232:242] = r'''
constexpr double rho=.258;
struct S{V P,E,T;};
using Input=array<double,11>;
S at(Run& r,double u){
  double t=fmod(u+10*pi,2*pi)/(pi/2);
  int k=int(t);t-=k;
  if(t>.5){k=4+(k+1)%4;t=1-t;}
  t*=2*r.U;
  int j=min(int(t),r.U-1);t-=j;
  auto&A=r.point(r.M,j);auto&B=r.point(r.M,j+1);
  V p=r.act(A.P*(1-t)+B.P*t,k);
  V e=r.act(A.E*(1-t)+B.E*t,k);
  V f=r.act(A.T*(1-t)+B.T*t,k)*(k<4?1:-1);
  return {p*(1/rho),e,f};
'''.splitlines(keepends=True)
    source[213:215] = r'''   for(int j=1;j<12;j++)shell.push_back({e*1.260+z*(-.259-(1.02-.518)*j/12),e,{},j,0,l});
   for(int j=0;j<24;j++)shell.push_back({e*(1.001*j/24)+z*(-1.02),z*(-1),{},j,-2,l});
'''.splitlines(keepends=True)
    source[209:210] = r'''     V p=e*1.001+z*(-.51+s*(.51-.259))+n*.259;
'''.splitlines(keepends=True)
    source[167:168] = r'''     if(k>3.76)lp+=pow(k-3.76,4); if(i==M&&j%(U/16)==0)cout<<setprecision(14)<<"rim "<<N<<" "<<j<<" "<<u<<" "<<b.l<<" "<<b.m<<" "<<b.n<<" "<<r.k<<endl;if(!isfinite(k))throw runtime_error("invalid row");
'''.splitlines(keepends=True)
    source[3:5] = r'''constexpr double pi=3.141592653589793, W=pi/4; double Amax=2.2568432223725354;
double par[]={3.7707072446339414,3.5592795032878199,3.4649405005080696,3.757691485756816,4.4427601509527319,5.1857312309156711,6.1875848203021615,7.0480268757976523,7.5896953387148454,8.4368471099572524,9.9905319112572109,11.590193774575576,13.705139736776642,10.6,10.6};
'''.splitlines(keepends=True)
if case == 5:
    source[232:268] = r'''
int main(){for(int n:{1408,2816,3520}){Run r(n);r.metric();r.fan();r.develop();}}
'''.splitlines(keepends=True)
    source[213:215] = r'''   for(int j=1;j<12;j++)shell.push_back({e*1.260+z*(-.259-(1.02-.518)*j/12),e,{},j,0,l});
   for(int j=0;j<24;j++)shell.push_back({e*(1.001*j/24)+z*(-1.02),z*(-1),{},j,-2,l});
'''.splitlines(keepends=True)
    source[209:210] = r'''     V p=e*1.001+z*(-.51+s*(.51-.259))+n*.259;
'''.splitlines(keepends=True)
    source[172:172] = r'''     if(i==M){
       auto vec=[](V a){cout<<" "<<a.x<<" "<<a.y<<" "<<a.z;};
       cout<<setprecision(17)<<"sector "<<N<<" "<<j<<" "<<W-u;
       vec(F.P);vec(F.E);vec(F.T);vec(F.N);cout<<" "<<b.l<<" "<<b.m<<" "<<b.n<<endl;
     }
'''.splitlines(keepends=True)
    source[3:5] = r'''constexpr double pi=3.141592653589793, W=pi/4; double Amax=2.2568432223725354;
double par[]={3.7707072446339414,3.5592795032878199,3.4649405005080696,3.757691485756816,4.4427601509527319,5.1857312309156711,6.1875848203021615,7.0480268757976523,7.5896953387148454,8.4368471099572524,9.9905319112572109,11.590193774575576,13.705139736776642,10.6,10.6};
'''.splitlines(keepends=True)
if case == 6:
    source[232:268] = r'''
int main(){for(int n:{2000,3200,4000}){Run r(n);r.metric();r.fan();r.develop();}}
'''.splitlines(keepends=True)
    source[213:215] = r'''   for(int j=1;j<12;j++)shell.push_back({e*1.260+z*(-.259-(1.02-.518)*j/12),e,{},j,0,l});
   for(int j=0;j<24;j++)shell.push_back({e*(1.001*j/24)+z*(-1.02),z*(-1),{},j,-2,l});
'''.splitlines(keepends=True)
    source[209:210] = r'''     V p=e*1.001+z*(-.51+s*(.51-.259))+n*.259;
'''.splitlines(keepends=True)
    source[183:183] = r'''  auto w=V{-sqrt((1-.16*.16)/2),-sqrt((1-.16*.16)/2),.16};
  for(int j=U;j>=0;j--){
    auto&F=point(M,j);
    double theta=W-W*j/U;
    if(theta>.451)break;
    cout<<setprecision(13)<<"trace "<<N<<" "<<j<<" "<<theta<<" "<<F.P.z<<" "<<F.E.z<<" "<<F.N.z<<" "<<w.dot(F.T)<<" "<<w.dot(F.E)<<" "<<w.dot(F.N)<<" "<<w.dot(F.P-p.P)<<" "<<r.r*old[j].n<<endl;
  }
  for(double theta:{0.,.05,.075,.09,.10,.11,.13,.15,.16,.18,.2,.25,.3,.35,.4}){
    int j=U-int(round(theta*U/W));
    auto&F=point(M,j);
    cout<<setprecision(9)<<"want "<<N<<" "<<j<<" "<<W-W*j/U<<" "<<F.P.z<<" "<<F.E.z<<" "<<F.N.z<<" "<<w.dot(F.T)<<" "<<w.dot(F.E)<<" "<<w.dot(F.N)<<" "<<w.dot(F.P-p.P)<<" "<<r.r*old[j].n<<endl;
  }
'''.splitlines(keepends=True)
    source[3:5] = r'''constexpr double pi=3.141592653589793, W=pi/4; double Amax=2.2568432223725354;
double par[]={3.7707072446339414,3.5592795032878199,3.4649405005080696,3.757691485756816,4.4427601509527319,5.1857312309156711,6.1875848203021615,7.0480268757976523,7.5896953387148454,8.4368471099572524,9.9905319112572109,11.590193774575576,13.705139736776642,10.6,10.6};
'''.splitlines(keepends=True)
if case == 7:
    source[268:268] = r'''int main(){
 for(int n:{2400,3600,4800}){
   Run r(n);r.run();if(n==3600)sweep(r);
 }
}
'''.splitlines(keepends=True)
    source[265:267] = r''' test(r,best,true);
'''.splitlines(keepends=True)
    source[260:264] = r'''   x[9]=x[7]=tan(x[5]);x[10]=x[8]=tan(x[6]);
   double z=test(r,x);
   for(int step=0;step<350;step++){
     Input y=x;
     double scl=.36*exp(-step/84.),q=(unif()-.5)*scl;
     int a=int(unif()*14);
     if(a<11)y[a]+=q;
     else if(a<13){
        int b=a-11;y[5+b]+=q;y[7+b]+=q;y[9+b]+=q;
     }else{y[3]+=q;y[4]-=q;}
     if(abs(y[1])<.22||abs(y[1])>pi+.05)continue;
     double w=test(r,y);
     if(w>z){x=y;z=w;}
   }
   if(z>score){score=z;best=x;}
'''.splitlines(keepends=True)
    source[243:259] = r'''double error(double t,double L){
 return hypot(L-sin(t),1-cos(t));
}
double test(Run&r,const Input&v,bool show=false){
 auto P=at(r,v[0]),Q=at(r,v[0]+v[1]),M=at(r,v[0]+v[2]),O=at(r,v[0]+v[1]+v[2]);
 V p1=P.E*cos(v[3])+P.T*sin(v[3]),p2=Q.E*cos(v[4])+Q.T*sin(v[4]);
 V m1=M.E*cos(v[3])+M.T*sin(v[3]),m2=O.E*cos(v[4])+O.T*sin(v[4]);
 double t=v[5],u=v[6];if(min(t,u)<0||max(t,u)>2.4)return -10;
 double pmin=tan(t/2),qmin=tan(u/2);
 double l=max(pmin,v[7]),k=max(qmin,v[8]),j=max(pmin,v[9]),h=max(qmin,v[10]);
 double d=((P.P-Q.P+p1*l-p2*k).norm()+error(t,l)+error(u,k))/2;
 double b=((M.P-O.P+m1*j-m2*h).norm()-error(t,j)-error(u,h))/2;
 if(show){
   cout<<"trial "<<r.N<<" "<<d<<" "<<b<<" "<<b-asin(min(1.,d));
   for(auto w:v)cout<<" "<<w;cout<<endl;
 }
 return b-asin(min(1.,d))-70*max(0.,d-.9999)-max(0.,.2-t-u)-max(0.,.2-d);
}
void sweep(Run&r){
 mt19937_64 gen(64872123);
 auto unif=[&](){return uniform_real_distribution<double>(0,1)(gen);};
 Input best{};double score=-100;
 for(int i=0;i<45000;i++){
   Input x{};x[0]=W*unif();x[1]=.2+unif()*(pi-.2);x[2]=(unif()-.5)*pi;
   x[3]=unif()*2*pi;x[4]=unif()*2*pi;x[5]=unif()*1.15;x[6]=unif()*1.15;
   if(i%3==0){x[0]=0;x[1]=pi/2;x[2]=pi/4;}
   if(i%2==0){
    auto P=at(r,x[0]),Q=at(r,x[0]+x[1]);auto D=Q.P-P.P;
    x[3]=atan2(P.T.dot(D),P.E.dot(D));x[4]=atan2(-Q.T.dot(D),-Q.E.dot(D));
'''.splitlines(keepends=True)
    source[232:242] = r'''
constexpr double rho=.2582;
struct S{V P,E,T;};
using Input=array<double,11>;
S at(Run& r,double u){
  double t=fmod(u+10*pi,2*pi)/(pi/2);
  int k=int(t);t-=k;
  if(t>.5){k=4+(k+1)%4;t=1-t;}
  t*=2*r.U;
  int j=min(int(t),r.U-1);t-=j;
  auto&A=r.point(r.M,j);auto&B=r.point(r.M,j+1);
  V p=r.act(A.P*(1-t)+B.P*t,k);
  V e=r.act(A.E*(1-t)+B.E*t,k);
  V f=r.act(A.T*(1-t)+B.T*t,k)*(k<4?1:-1);
  return {p*(1/rho),e,f};
'''.splitlines(keepends=True)
    source[213:215] = r'''   for(int j=1;j<12;j++)shell.push_back({e*1.260+z*(-.259-(.665-.259)*j/12),e,{},j,0,l});
   for(int j=0;j<24;j++)shell.push_back({e*(.46*j/24)+z*(-1.465),z*(-1),{},j,-2,l});
'''.splitlines(keepends=True)
    source[209:210] = r'''     V p=e*(s==1?1.001:.460)+z*(s==1?-.259:-.665)+n*(s==1?.259:.8);
'''.splitlines(keepends=True)
    source[202:203] = r'''  // The comparison shell uses the deeper independent lower elbow, no capping of the moving hole.
'''.splitlines(keepends=True)
    source[183:183] = r'''  auto w=V{-sqrt((1-.16*.16)/2),-sqrt((1-.16*.16)/2),.16};
  array<double,4> ext{-5,-5,5,5};
  for(int j=U;j>=0;j--){
    auto&F=point(M,j);double theta=W-W*j/U;
    ext[0]=max(ext[0],F.P.z);ext[1]=max(ext[1],F.E.z);
    ext[2]=min(ext[2],w.dot(F.N));ext[3]=min(ext[3],old[j].n);
    if(theta>=.16){
     auto &A=point(M,j+1);double t=(theta-.16)*U/W;
     cout<<setprecision(12)<<"support "<<N<<" "<<theta;for(auto q:ext)cout<<" "<<q;
     cout<<" "<<w.dot(F.E*(1-t)+A.E*t)<<" "<<w.dot(F.P*(1-t)+A.P*t-p.P)<<endl;
     break;
    }
  }
'''.splitlines(keepends=True)
    source[3:5] = r'''constexpr double pi=3.141592653589793, W=pi/4; double Amax=2.2568432223725354;
double par[]={3.7707072446339414,3.5592795032878199,3.4649405005080696,3.757691485756816,4.4427601509527319,5.1857312309156711,6.1875848203021615,7.0480268757976523,7.5896953387148454,8.4368471099572524,9.9905319112572109,11.590193774575576,13.705139736776642,10.6,10.6};
'''.splitlines(keepends=True)
sys.stdout.writelines(source)
