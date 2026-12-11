// Static points in the frame of the lower disk tested against all moving labels.
#include <bits/stdc++.h>
using namespace std;
constexpr double Pi=3.14159265358979323846;
double tau,B,R,arm;
struct V{
 double x=0,y=0,z=0;
 V operator+(V a)const{return {x+a.x,y+a.y,z+a.z};}
 V operator-(V a)const{return {x-a.x,y-a.y,z-a.z};}
 V operator*(double k)const{return {x*k,y*k,z*k};}
 double dot(V a)const{return x*a.x+y*a.y+z*a.z;}
 double sq()const{return dot(*this);}
 double norm()const{return sqrt(sq());}
 V rot(double a)const{return {x*cos(a)-y*sin(a),x*sin(a)+y*cos(a),z};}
};
struct Mark{V p,n;};
double cap(double a){if(a<=0)return 0;if(a>=1)return 1;double p=exp(-1/a);return p/(p+exp(-1/(1-a)));}
constexpr double eps=.001,kappa=3.45,W=Pi/kappa+eps;
double d0=0,h0=0;
void ramp(){
 int N=1000;
 double b=0;
 for(int i=0;i<N;i++){
  double db=kappa*cap((i+.5)/N)*eps/N;
  d0+=cos(b+db/2)*eps/N;h0+=sin(b+db/2)*eps/N;b+=db;
 }
 d0-=sin(b)/kappa;h0-=(1-cos(b))/kappa;
}
Mark cylinder(double x,double y){
 if(x<=1)return {{x,y,0},{0,0,1}};
 if(x>=1+W)return {{2+W-x,y,2*(h0+1/kappa)},{0,0,-1}};
 double a=clamp(kappa*(x-1-eps/2),0.,Pi),s=sin(a),c=cos(a);
 return {{1+d0+s/kappa,y,h0+(1-c)/kappa},{-s,0,c}};
}
vector<Mark> marks(double t){
 vector<Mark> q;
 for(int j=0;j<3;j++){
  auto add=[&](V a){
   a=a.rot(t);auto m=cylinder(a.x,a.y);
   m.p=m.p.rot(2*Pi*j/3);m.n=m.n.rot(2*Pi*j/3);q.push_back(m);
  };
  
  for(double y:{.288,0.,-.288})add({1.754-y*tan(.03),y});
  for(double a:{-.166,.166})for(double r:{1.31,1.48,1.635,1.75})add(V{r,0}.rot(a));
  if(B==0)continue;
  V p0={1.749,0},p1=V{B,arm}.rot(-tau),p2=V{B,0}.rot(-tau);
  add(p2);add(p1);
  for(int k=1;k<=4;k++)add(p0+(p1-p0)*(k*.2));
  for(int k=0;k<8;k++)add(p2+V{.03,0}.rot(2*Pi*k/8));
 }
 return q;
}
double lower(const Mark&a,const Mark&b){
 V v=b.p-a.p;double d=v.norm();
 if(d<R*Pi)return d;
 V u=v*(1/d);
 auto loss=[](double t){
  t=abs(t);return asin(min(1.,t))-t;
 };
 double best=d;
 for(int j=0;j<6;j++){
   best=max(best,u.dot(v)+R*(loss(u.dot(a.n))+loss(u.dot(b.n))));
   V w=v;
   for(V n:{a.n,b.n}){
    double s=u.dot(n),m=sqrt(max(1.e-10,1-s*s));
    w=w+(n-u*s)*(R*copysign(1/m-1,s));
   }
   u=w*(1/w.norm());
 }
 return best;
}
struct Shot {int i;double d;};
double upper(V v,double D2,double z,double pad){
 // All lengths here in units R. Minimize the unpadded endpoint bound.
 z=abs(z);double h=sqrt(max(0.,D2-z*z));
 double r2=1+D2+2*z;
 if(r2>=9)return 1.e4;
 double c2=(r2-1)*.5;
 if(c2>=D2){
  double d=sqrt(D2)+pad;
  return d<2?2*asin(.5*d):1.e4;
 }
 double c=sqrt(c2)+pad;
 if(c>=2)return 1.e4;
 double a=atan2(h,1+z)-acos(clamp((r2+3)/(4*sqrt(r2)),-1.,1.));
 return a+2*asin(.5*c);
}

struct Scan{
 int num;
 vector<vector<Mark>> a;
 Scan(int num0):num(num0){
  vector<Mark> p0=marks(0);
  a.resize(p0.size());
  for(int k=0;k<=num;k++){
    double t=(k%2==0?k/2:num-(k-1)/2)*.78/num;
    auto b=marks(t);
    for(int i=0;i<(int)a.size();i++)a[i].push_back({b[i].p.rot(-t),b[i].n.rot(-t)});
  }
 }
 void run(double hi,double Z,double pad){
  int used=0,inside=0,seen=0,raw=0;double xlo=2,xhi=-2,lo=2,up=-2;
  vector<V> chosen;
  vector<Mark> init;
  for(auto&l:a)init.push_back({l[0].p+l[0].n*hi,l[0].n});
  for(int j=0;j<210;j++)for(int i=0;i<=177;i++){
    double angle=j*(2*Pi/3/210)-.4,rad=i*.01;
    V x=V{rad,0,Z}.rot(angle);
    bool ok=true;
    for(auto&m:init)if((m.p-x).norm()>9*hi+pad){ok=false;break;}
    if(!ok)continue;
    raw++;
    for(auto &l:a){
     double top=1.e8,bot=0;
     for(auto&m:l){
       V d=(x-m.p)*(1/R);double z=abs(d.dot(m.n)),q=d.sq();
       if(1+q-2*z<pow(1-pad/R,2)){ok=false;break;}
       if(q<8.)top=min(top,upper(d,q,z,pad/R));
       double h=sqrt(max(0.,q-z*z)),dlen=sqrt(q);
       double g=dlen;
       if(dlen-pad/R>Pi/2){
        double r=z/dlen;g=max(g,dlen+asin(min(1.,r))-r);
        g=max(g,z+Pi/2-1);
       }
       bot=max(bot,(g-pad/R)/1.0000011);
       if(bot>top+.0002){ok=false;break;}
     }
     if(!ok)break;
    }
    if(!ok)continue;
    used++;lo=min(lo,rad);up=max(up,rad);xlo=min(xlo,angle);xhi=max(xhi,angle);
    if(rad<=1.37)inside++;
    if(rad>=.75&&rad<=1.37)seen++;
    if(chosen.empty()||(chosen.back()-x).norm()>.4)chosen.push_back(x);
  }
  cout<<setprecision(8)<<"bounds "<<Z<<" "<<R<<" "<<hi<<" "<<pad<<" "<<raw<<" "<<used<<" "<<inside<<" "<<seen<<" "<<lo<<" "<<up<<" "<<xlo<<" "<<xhi<<endl;
  if(Z==.58&&pad<.001){
    cout<<"control "<<R;
    for(int j=0;j<min(16,(int)chosen.size());j++)cout<<" ("<<chosen[j].x<<","<<chosen[j].y<<")";
    cout<<endl;
  }
 }
};
int main(){
 ramp();B=2.2;tau=.315;arm=.11;
 Scan g(16);
 for(auto [r,b]:vector<pair<double,double>>{{.266,.274},{.274,.282},{.282,.290}}){
   R=r;
   for(double z:{.44,.49,.54,.58,.62,.67,.72,.77,.82,.87})g.run(b,z,.0001);
   g.run(b,.58,.011);
 }
}
