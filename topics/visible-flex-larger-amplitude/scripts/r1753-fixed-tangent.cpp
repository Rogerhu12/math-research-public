// Horizontal tangent directions at a hypothesized rigid return.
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
 if((x>.99999999&&x<1.00100001)||(x>1+W-.00100001&&x<1+W+.00000001))return {{},{}};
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

struct Witness{V D;double L;};
struct Trial{V d,n;double lower;};
double GG(double r){
 r=max(r,2.);return r>=2.99999999?20:acos(1/r)+2*asin((r-1)*.5);
}
double shoot(double q,double a,double t){
 double A=max(abs(a+t),abs(a+sin(t))),B=sqrt(max(0.,q-a*a))+1-cos(t);
 return sqrt(A*A+B*B);
}
struct Check {
 vector<vector<Mark>> path;
 vector<V> centers;
 double high;
 long long cells=0,blocked=0,tangent=0,miss=0;
 Check(double H):high(H){
  for(int k=0;k<=16;k++){
    double t=.78*k/16;auto m=marks(t);
    if(!k)path.resize(m.size());
    for(int i=0;i<(int)m.size();i++){
      auto q=m[i];q.p=q.p.rot(-t);q.n=q.n.rot(-t);
      if(!k&&q.n.sq()>.5)centers.push_back(q.p+q.n*high);
      path[i].push_back(q);
    }
  }
 }
 bool turntest(const vector<Witness>&w,const vector<Trial>&v,double pad,double angle,double eps){
   V t{cos(angle),sin(angle),0};
   for(auto&a:w)if(abs(t.dot(a.D))>a.L+eps*a.D.norm()+2.e-7)return true;
   for(auto&a:v){
     V d1=a.d+a.n,d2=a.d-a.n;
     double q1=d1.sq(),q2=d2.sq();
     double f=t.dot(a.d)<0?1.:-1.,a1=f*t.dot(d1),a2=f*t.dot(d2);
     for(double r:{.55,.75,.35,.95,.18,1.2}){
       double m=max(shoot(q1,a1,r),shoot(q2,a2,r))+pad+r*eps+2.e-7;
       if(m<3&&r+GG(m)+1.e-6<a.lower)return true;
     }
   }
   return false;
 }
 void check(double x,double y,double h){
   if(y+h<-(x+h)/sqrt(3.))return;
   V c{x,y,2/kappa}; double pad=(sqrt(2.)*h+.000012)/R;
   if(c.norm()>2.14+sqrt(2.)*h)return;
   cells++;
   vector<Witness>w;vector<Trial>v;
   for(auto&a:centers){
     V D=c-a;
     if(D.norm()>9*high+pad*R)return;
     double b=(D.sq()+high*high-pow(8*high+pad*R,2))/(2*high);
     if(b>0)w.push_back({D,sqrt(max(0.,D.sq()-b*b))});
   }
   for(auto&p:path){
     double top=1.e8,bot=0;
     for(auto&a:p){
       if(a.n.sq()<.5)continue;
       V d=(c-a.p)*(1/R);double q=d.sq(),z=abs(d.dot(a.n));
       double qr=1+q+2*z;
       if(sqrt(max(0.,1+q-2*z))+pad<.9999999)return;
       if(qr<9){
        double H=sqrt(max(0.,q-z*z)),r=sqrt(qr),t0=atan2(H,1+z),t1=t0-acos(clamp((qr+3)/(4*r),-1.,1.));
        for(double s:{0.,max(0.,t1),t0}){
         double rem=hypot(H-sin(s),z+1-cos(s))+pad;
         if(rem<1.9999999)top=min(top,s+2*asin(.5*rem));
        }
       }
       double D=sqrt(q),g=D;
       if(D-pad>Pi/2){
         double r=min(1.,z/D);
         g=max(g,D+asin(r)-r);g=max(g,z+Pi/2-1);
       }
       bot=max(bot,(g-pad)/1.0000011);
       if(bot>top+.000001)return;
     }
     if(h<=.009&&bot>2.3)for(int k:{0,2,4,6,8,10,12,14,16}){
       auto &a=p[k];if(a.n.sq()<.5)continue;V d=(c-a.p)*(1/R);
       if(d.sq()<16.)v.push_back({d,a.n,bot});
     }
   }
   blocked++;
   if(h<=.009){
     int m=h>.002?48:128;bool proven=true;
     double first=-1;
     for(int k=0;k<m;k++)if(!turntest(w,v,pad,Pi*(k+.5)/m,Pi*.5/m+1.e-9)){
      first=Pi*(k+.5)/m;proven=false;break;
     }
     if(proven){tangent++;return;}
     if(h<.00055){
       if(miss++<8)cout<<"candidate "<<R<<" "<<x<<" "<<y<<" "<<h<<" "<<first<<endl;
       return;
     }
   }
   for(double a:{-.5,.5})for(double b:{-.5,.5})check(x+h*a,y+h*b,h*.5);
 }
 void run(){
  check(1.04,.48,1.60);
  cout<<"bounds "<<R<<" "<<high<<" "<<cells<<" "<<blocked<<" "<<tangent<<" "<<miss<<endl;
 }
};
int main(){
 B=2.20;tau=.315;arm=.110;d0=.0005;h0=0;
 for(int j=0;j<8;j++){
  R=.266+.003*j;Check g(R+.003);g.run();
 }
}
