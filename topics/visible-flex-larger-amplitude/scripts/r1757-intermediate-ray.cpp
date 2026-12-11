// Adaptive platform cover with a middle path and independent rays to its intersections.
#include <bits/stdc++.h>
using namespace std;
using D=long double;
static_assert(numeric_limits<D>::digits>=64);
constexpr D Pi=3.141592653589793238462643383279502884L;


constexpr D eps=.000001L,T=.78L,kappa=3.45L,A=2.001L+Pi/kappa,Z=2/kappa;
D sq(D t){return t*t;}
D sn(D x){
 assert(abs(x)<1.6L); D v=x,y=x;
 for(int n=2;n<=24;n+=2){y*=(-x*x)/(n*(n+1));v+=y;}return v;
}
D cs(D x){
 assert(abs(x)<1.6L); D v=1,y=1;
 for(int n=1;n<=23;n+=2){y*=(-x*x)/(n*(n+1));v+=y;}return v;
}
D arc(D t){
 if(t<0||t>.99999999L)return 20;
 D g=asin(t)+.000001L;
 return g>=0&&g<1.57079632L&&sn(g)>t+1.e-12L?g:20;
}
D rt(D x){
 D t=sqrt(max(x,0.L));assert(t>=0&&abs(t*t-max(x,0.L))<1.e-13L);return t;
}

struct V{
 D x=0,y=0,z=0;
 V operator+(V a)const{return {x+a.x,y+a.y,z+a.z};}
 V operator-(V a)const{return {x-a.x,y-a.y,z-a.z};}
 V operator*(D k)const{return {x*k,y*k,z*k};}
 D dot(V a)const{return x*a.x+y*a.y+z*a.z;}
 D norm()const{return rt(dot(*this));}
 V turn(int s)const{
   constexpr D b=.86602540378443864676L;return {-.5L*x-s*b*y,s*b*x-.5L*y,z};
 }
};
struct Mark{V p,n;};
Mark cyl(D x,D y,int sign){
 D a=3.45L*(x-1.0005L);assert(a>0&&a<Pi);
 D s=a>Pi/2?sn(Pi-a):sn(a),c=a>Pi/2?-cs(Pi-a):cs(a);
 return {V{1.0005L+s/kappa,y,(1-c)/kappa}.turn(sign),V{-s,0,c}.turn(sign)};
}
const Mark Q=cyl(1.745L,.293L,-1);
const Mark Q1=cyl(1.745L*cs(T)-.293L*sn(T),1.745L*sn(T)+.293L*cs(T),-1);
const Mark opposite=cyl(1.761L,-.296L,1);
const Mark side=cyl(1.745L,.293L,1);
D upper(D h,D z){
 D r=h*h+sq(1+z);if(r>8.999999L)return 20;
 D g=atan2(h,1+z)-acos(clamp((r+3)/(4*sqrt(r)),0.L,1.L));
 if(!(g>0&&g<h-eps&&g<1.57L))g=0;
 D t=rt(sq(h-sn(g))+sq(z+1-cs(g)))+.00004L;
 return g+2*arc(.5L*t);
}
struct Point{V p;D q,a;};
D maxabs(D x,D y){return max(abs(x),abs(y));}
struct Box{
 D x,X,y,Y,R,H,target=0;
 bool empty(){
   if(sq(A-X)+y*y>sq(A-2.30939L*R)+1.e-8L)return true;
   if((A-x)*cs(T)+Y*sn(T)<A-1-.0000001L)return true;
   V c=side.p+side.n*H;
   if(sq(x-c.x)+sq(y+c.y)>sq(8*H+.00002L))return true;
   D vx=A-(A-x)*cs(T)-Y*sn(T)-Q1.p.x;
   D vy=(A-X)*sn(T)-Y*cs(T)-Q1.p.y;
   target=(rt(sq(max(0.L,vx))+sq(vy)+sq(Z-Q1.p.z))-.00004L)/R/1.0000011L;
   assert(vy>1);
   return false;
 }
 Point pt(V a){
   V d=(a-Q.p)*(1/R); D u=d.dot(Q.n);
   D h=rt(sq(maxabs(x-a.x,X-a.x))+sq(maxabs(y+a.y,Y+a.y)))/R;
   return {a,upper((d-Q.n*u).norm(),abs(u)),upper(h,abs(a.z-Z)/R)};
 }
 bool test(Point a,Point b){
   if(a.q+b.a>=target)return false;
   D t=(a.p-b.p).norm()/(2*R)+eps;
   return t<1&&a.q+b.a+2*arc(t)<target-eps;
 }
 V outside(D s,D z){
   V c=opposite.p+opposite.n*H;
   D d=rt(sq(9*H+.00003L)-sq(c.x-s)-sq(c.z-z))-c.y;
   constexpr D k=.86602540378443864676L;
   D low=-.5L*X+k*y,high=-.5L*x+k*Y,hy=k*x+.5L*y;
   D e=max({0.L,s-high,low-s});
   D q=rt(sq(9*H+.00003L)-sq(e)-sq(Z-H-z))-hy;
   d=min(d,q);
   assert(max(sq(c.x-s)+sq(c.y+d)+sq(c.z-z),sq(e)+sq(hy+d)+sq(Z-H-z))>sq(9*H+.00002L));
   return {s,-d,z};
 }
 vector<Point> core,tail;
 template<class T>bool match(const T& edges,Point m){
   for(auto &[p,q]:edges)if(test(p,m)&&test(m,q))return true;return false;
 }
 using Edges=vector<pair<Point,Point>>;
 Edges pairs(vector<Point>&set){
   Edges ans;
   for(auto &p:set)if(p.q<10)for(auto&q:set)if(q.a<10&&test(p,q))ans.push_back({p,q});
   return ans;
 }

 vector<Point> inner;
 D detour(V a,V b){
   D c=(a-b).norm()/(2*R)+eps;
   return c>=1?20:2*arc(c);
 }
 // One common branch (direct, or via an exit between any two prescribed sides)
 // for each label and each subsegment of the middle path.
 D via(Point l,Point r,const vector<Point>&side,bool q,D cap){
   D best=20;
   for(const Point &c:side){
      D g=q?c.q:c.a;
      if(g>=min(cap,best))continue;
      D d=max((l.p-c.p).norm(),(r.p-c.p).norm())/(2*R)+eps;
      if(d>=1||g+2*d>=min(cap,best)+eps)continue;
      best=min(best,g+2*arc(d));
   }
   return best;
 }
 D cost(Point l,Point r,bool q){
   D now=q?max(l.q,r.q):max(l.a,r.a);
   D u=via(l,r,inner,q,now);
   if(u>=now)return now;
   return min(now,max(u,via(l,r,tail,q,now)));
 }
 bool middle(Point l,Point r,int d){
   if(cost(l,r,true)+cost(l,r,false)<target-eps)return true;
   if(!d)return false;
   Point m=pt((l.p+r.p)*.5L);
   return middle(m,r,d-1)&&middle(l,m,d-1);
 }
 int run(int fine){
   for(D z:{Z,.55L,.61L,.66L,.70L})for(int j=0;j<=47;j++){
     auto p=pt(outside(.18L+j*.02L,z));
     if(min(p.a,p.q)<10)tail.push_back(p);
   }
   auto finish=pairs(tail);
   for(D z:{.33L,.38L,.42L,.45L,.48L,.50L,.53L}){
     if(z>2*R-.0001L)continue;
     D l=.60L+rt(R*R-sq(z-R))-.0002L;
     for(int j=-3;j<=17;j++){
       D t=.03L*j; V v{t,-rt(l*l-t*t),z};
       assert(sq(rt(v.x*v.x+v.y*v.y)-.60L)+sq(v.z-R)<sq(R-eps));
       auto a=pt(v);if(min(a.a,a.q)<10)core.push_back(a);
     }
   }
   auto start=pairs(core);if(start.empty())return 2;
   for(D z:{Z,.55L,.61L,.51L,.46L})for(D y0:{1.16L,1.21L,1.26L,1.11L,1.06L,1.0L,.92L,.86L,.80L})for(int j=10;j>=0;j--){
     auto m=pt({.13L+.03L*j,-y0,z});
     if(test(m,m)&&match(start,m)){
       if(match(finish,m))return 0;
       inner.push_back(m);
     }
   }
   if(inner.empty())return 2;
   for(D x0:{.68L,.65L,.71L,.62L,.74L,.59L,.77L,.80L}){
      auto a=pt(outside(x0,Z));
      if(!middle(a,a,0))continue;
      for(D y0:{1.26L,1.21L,1.16L,1.31L}){
        auto b=pt({x0,-y0,Z});
        if(middle(b,a,6)&&middle(inner.front(),b,6))return 4;
      }
   }
   return 1;
 }
};
long long counts[10][5]{};
D xlo=4,xhi=0,ylo=4,yhi=0,rlo=4,rhi=0;
void cover(D x,D X,D y,D Y,D r,D H,int d){
 Box b{x,X,y,Y,r,H};
 if(b.empty()){counts[d][0]++;return;}
 int status=b.run(1);
 if(!status||status==4){counts[d][status==4?4:1]++;return;}
 counts[d][status+1]++;
 if(d==4){
   xlo=min(xlo,x);xhi=max(xhi,X);ylo=min(ylo,y);yhi=max(yhi,Y);rlo=min(rlo,r);rhi=max(rhi,H);
   if(counts[d][status+1]<=6)cout<<setprecision(10)<<"candidate "<<status<<" "<<x<<" "<<X<<" "<<y<<" "<<Y<<" "<<r<<" "<<H<<endl;
   return;
 }
 D xm=(x+X)/2,ym=(y+Y)/2,rm=(r+H)/2;
 for(int a:{0,1})for(int c:{0,1})for(int j:{0,1})
  cover(a?xm:x,a?X:xm,c?ym:y,c?Y:ym,j?rm:r,j?H:rm,d+1);
}
int main(){
 for(int k=0;k<18;k++){
   for(int i=0;i<17;i++)for(int j=0;j<36;j++){
      D x=.58L+.025L*i,y=.30L+.025L*j,r=.254L+.002L*k;
      cover(x-eps,x+.025L+eps,y-eps,y+.025L+eps,r-eps,min(r+.002L+eps,.289856L),0);
   }
   cout<<"control "<<k<<" "<<counts[0][1]<<endl;
 }
 for(int d=0;d<=4;d++){
    cout<<"bounds "<<d;for(auto v:counts[d])cout<<" "<<v;cout<<endl;
 }
 cout<<setprecision(12)<<"gap "<<xlo<<" "<<xhi<<" "<<ylo<<" "<<yhi<<" "<<rlo<<" "<<rhi<<endl;
}
