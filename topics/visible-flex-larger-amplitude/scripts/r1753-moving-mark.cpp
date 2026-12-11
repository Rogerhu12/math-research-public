// A horizontal tangent in the first placement only, with a moving mark.
#include <bits/stdc++.h>
using namespace std;
using Real=long double;
static_assert(numeric_limits<Real>::digits>=64);
constexpr Real Pi=3.141592653589793238462643383279502884L;
Real tau,B,R,arm;
Real sn(Real x){
 assert(abs(x)<7);
 Real y=x,v=x;
 for(int n=2;n<=54;n+=2){
  y*=(-x*x)/(n*(n+1));v+=y;
 }
 return v;
}
Real cs(Real x){
 assert(abs(x)<7);
 Real y=1,v=1;
 for(int n=1;n<=53;n+=2){
  y*=(-x*x)/(n*(n+1));v+=y;
 }
 return v;
}
Real arc(Real t){
 if(t<0||t>.99999999L)return 20;
 Real g=asin(t)+.000001L;
 return g>=0&&g<1.57079632L&&sn(g)>t+1.e-12L?g:20;
}
Real loss(Real x){
 Real g=asin(clamp(x,0.L,1.L))-.000001L;
 return g>=0&&g<1.57079632L&&sn(g)<x-1.e-12L?g-sn(g):0;
}
Real GG(Real r){
 r=max(r,2.L);
 if(r>2.99999995L)return 20;
 Real g=acos(1/r)+.000001L;
 return g>=0&&g<1.4L&&cs(g)<1/r-1.e-12L?g+2*arc((r-1)*.5L):20;
}
Real rt(Real x){
 Real t=sqrt(max(x,0.L));assert(t>=0&&abs(t*t-max(x,0.L))<1.e-13L);return t;
}
struct V{
 Real x=0,y=0,z=0;
 V operator+(V a)const{return {x+a.x,y+a.y,z+a.z};}
 V operator-(V a)const{return {x-a.x,y-a.y,z-a.z};}
 V operator*(Real k)const{return {x*k,y*k,z*k};}
 Real dot(V a)const{return x*a.x+y*a.y+z*a.z;}
 Real sq()const{return dot(*this);}
 Real norm()const{return rt(sq());}
 V rot(Real a)const{return {x*cs(a)-y*sn(a),x*sn(a)+y*cs(a),z};}
};
struct Mark{V p,n;};
constexpr Real eps=.001,kappa=3.45,W=Pi/kappa+eps;
Real d0=0,h0=0;
Mark cylinder(Real x,Real y){
 if((x>.99999999&&x<1.00100001)||(x>1+W-.00100001&&x<1+W+.00000001))return {{},{}};
 if(x<=1)return {{x,y,0},{0,0,1}};
 if(x>=1+W)return {{2+W-x,y,2*(h0+1/kappa)},{0,0,-1}};
 Real a=clamp(kappa*(x-1-eps/2),0.L,Pi),s=sn(a),c=cs(a);
 return {{1+d0+s/kappa,y,h0+(1-c)/kappa},{-s,0,c}};
}
vector<Mark> marks(Real t){
 vector<Mark> q;
 for(int j=0;j<3;j++){
  auto add=[&](V a){
   a=a.rot(t);auto m=cylinder(a.x,a.y);
   m.p=m.p.rot(2*Pi*j/3);m.n=m.n.rot(2*Pi*j/3);q.push_back(m);
  };
  
  for(Real y:{.288,0.,-.288})add({1.754-y*(sn(.03)/cs(.03)),y});
  for(Real a:{-.166,.166})for(Real r:{1.31,1.48,1.635,1.75})add(V{r,0}.rot(a));
  if(B==0)continue;
  V p0={1.749,0},p1=V{B,arm}.rot(-tau),p2=V{B,0}.rot(-tau);
  add(p2);add(p1);
  for(int k=1;k<=4;k++)add(p0+(p1-p0)*(k*.2));
  for(int k=0;k<8;k++)add(p2+V{.03,0}.rot(2*Pi*k/8));
 }
 return q;
}

struct Witness{V D;Real L;};
struct Trial{V d,n;Real lower;};
Real shoot(Real q,Real a,Real t){
 Real A=max(abs(a+t),abs(a+sn(t))),B=rt(max(0.L,q-a*a))+1-cs(t);
 return rt(A*A+B*B);
}
struct Check {
 vector<vector<Mark>> path;
 vector<V> centers;
 Real high;
 long long cells=0,blocked=0,tangent=0,miss=0;
 Check(Real H):high(H){
  for(int k=0;k<=16;k++){
    Real t=.78*k/16;auto m=marks(t);
    if(!k)path.resize(m.size());
    for(int i=0;i<(int)m.size();i++){
      auto q=m[i];q.p=q.p.rot(-t);q.n=q.n.rot(-t);
      if(!k&&q.n.sq()>.5)centers.push_back(q.p+q.n*high);
      path[i].push_back(q);
    }
  }
 }
 bool turntest(const vector<Witness>&w,const vector<Trial>&v,Real pad,Real angle,Real eps){
   V t{cs(angle),sn(angle),0};
   for(auto&a:w)if(abs(t.dot(a.D))>a.L+eps*a.D.norm()+2.e-6)return true;
   for(auto&a:v){
     V d1=a.d+a.n,d2=a.d-a.n;
     Real q1=d1.sq(),q2=d2.sq();
     Real f=t.dot(a.d)<0?1.:-1.,a1=f*t.dot(d1),a2=f*t.dot(d2);
     for(Real r:{.55,.75,.35,.95,.18,1.2}){
       Real m=max(shoot(q1,a1,r),shoot(q2,a2,r))+pad+r*eps+2.e-6;
       if(m<3&&r+GG(m)+1.e-5<a.lower)return true;
     }
   }
   return false;
 }
 void check(Real x,Real y,Real h){
   if(y+h<-(x+h)/rt(3.)-.000001)return;
   V c{x,y,2/kappa}; Real pad=(rt(2.)*h+.003025)/R;
   if(c.norm()>2.14+rt(2.)*h)return;
   cells++;
   vector<Witness>w;vector<Trial>v;
   for(auto&a:centers){
     V D=c-a;
     if(D.norm()>9*high+pad*R+2.e-6)return;
     Real b=(D.sq()+high*high-(8*high+pad*R)*(8*high+pad*R))/(2*high);
     if(b>0)w.push_back({D,rt(max(0.L,D.sq()-b*b))});
   }
   for(auto&p:path){
     Real top=1.e8,bot=0;
     for(auto&a:p){
       if(a.n.sq()<.5)continue;
       V d=(c-a.p)*(1/R);Real q=d.sq(),z=abs(d.dot(a.n));
       Real qr=1+q+2*z;
       if(rt(max(0.L,1+q-2*z))+pad<.999998)return;
       if(qr<9){
        Real H=rt(max(0.L,q-z*z));
        for(int l=0;l<=29;l++){
         Real s=l*.05L;
         if(l&&s>H-1.e-6L)break;
         Real h1=H-sn(s),z1=z+1-cs(s);
         Real rem=rt(h1*h1+z1*z1)+pad+1.e-6L;
         if(rem<1.9999999)top=min(top,s+2*arc(.5L*rem));
        }
       }
       Real D=rt(q),g=D;
       if(D-pad>Pi/2+.000001L){
         Real r=min(1.L,z/D);
         g=max(g,D+loss(r));g=max(g,z+Pi/2-1);
       }
       bot=max(bot,(g-pad)/1.0000011);
       if(bot>top+.00001)return;
     }
     if(h<=.009&&bot>2.3)for(int k:{0}){
       auto &a=p[k];if(a.n.sq()<.5)continue;V d=(c-a.p)*(1/R);
       if(d.sq()<16.)v.push_back({d,a.n,bot});
     }
   }
   blocked++;
   if(h<=.009){
     int m=h>.002?64:180;bool proven=true;
     Real first=-1;
     for(int k=0;k<m;k++)if(!turntest(w,v,pad,Pi*(k+.5)/m,Pi*.5/m+1.e-9)){
      first=Pi*(k+.5)/m;proven=false;break;
     }
     if(proven){tangent++;return;}
     if(h<.00055){
       if(miss++<8)cout<<"candidate "<<R<<" "<<x<<" "<<y<<" "<<h<<" "<<first<<endl;
       return;
     }
   }
   for(Real a:{-.5,.5})for(Real b:{-.5,.5})check(x+h*a,y+h*b,h*.5);
 }
 void run(){
  check(1.04,.48,1.60);
  cout<<"bounds "<<R<<" "<<high<<" "<<cells<<" "<<blocked<<" "<<tangent<<" "<<miss<<endl;
 }
};
int main(){
 B=2.20;tau=.315;arm=.110;d0=.0005;h0=0;
 for(int j=0;j<12;j++){
  R=.26599999L+.002L*j;Check g(R+.00200002L);g.run();
 }
}
