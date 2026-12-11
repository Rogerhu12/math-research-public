// Two-label forbidden regions from the full moving polar arm and upper disks.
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
  for(int k=0;k<24;k++)add(V{.6,0}.rot(2*Pi*k/72));
  for(int k=0;k<12;k++)add(V{.38,0}.rot(2*Pi*k/36));
  for(double a:{-.166,0.,.166}){
    double end=1.754*cos(.03)/cos(a-.03);
    for(int k=0;k<=12;k++)add(V{.601+(end-.601)*k/12,0}.rot(a));
  }
  for(int k=-4;k<=4;k++){double y=.072*k;add({1.754-y*tan(.03),y});}
  if(B==0)continue;
  V p0={1.749,0},p1=V{B,arm}.rot(-tau),p2=V{B,0}.rot(-tau);
  for(int k=0;k<=10;k++)add(p0+(p1-p0)*(k/10.));
  for(int k=1;k<=4;k++)add(p1+(p2-p1)*(k*.25));
  for(int k=0;k<12;k++)add(p2+V{.03,0}.rot(2*Pi*k/12));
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
 int m;vector<vector<double>> far;
 Scan(){
   m=marks(0).size();far.assign(m,vector<double>(m));
   for(int k=0;k<=32;k++){
    auto a=marks(.78*k/32);
    for(int i=0;i<m;i++)for(int j=0;j<i;j++){
      double v=lower(a[i],a[j])/(R*1.0000011);
      far[i][j]=far[j][i]=max(far[i][j],v);
    }
   }
 }

 void run(double h,double pad){
  vector<Mark>a=marks(0.);
  int nx=ceil(1.22/h),ny=ceil(1.38/h),nz=ceil(1.32/h),n=nx*ny*nz;
  vector<char> cover(n),side(n),seen(n);
  vector<double> gap(n,-1.e3);
  vector<pair<short,short>> pick(n);
  vector<Shot> cand;
  auto pt=[&](int l){return V{(l%nx)*h-.32,(l/nx%ny)*h-1.7,(l/nx/ny)*h};};
  double sm=-1.e8,sep=0;
  for(auto v:a)for(auto w:a)sep=max(sep,(v.p+v.n*R-w.p-w.n*R).norm());
  for(int l=0;l<n;l++){
   V x=pt(l);cand.clear();
   double farthest=0;
   for(int i=0;i<m;i++){
    V v=(x-a[i].p)*(1/R);
    double d2=v.sq(),z=v.dot(a[i].n);
    farthest=max(farthest,1+d2-2*z);
    if(d2>=8)continue;
    if(1+d2-2*abs(z)<pow(1-pad/R,2))side[l]|=z>0?1:2;
    double u=upper(v,d2,z,pad/R);
    if(u<10)cand.push_back({i,u});
   }
   bool ok=false;
   for(auto b:cand){
    for(auto c:cand){
      if(c.i>=b.i)break;
      double e=far[b.i][c.i]-b.d-c.d;
      if(e>.0003){ok=true;pick[l]={b.i,c.i};break;}
    }
    if(ok)break;
   }
   if(ok){cover[l]=1;gap[l]=(sqrt(farthest)-9)*R-pad;}
  }
  int largest=0,ci=0,co=0,cb=0,cn=0,ws=-1;
  vector<int> v;
  for(int s=0;s<n;s++)if(cover[s]&&!seen[s]){
   v.clear();v.push_back(s);seen[s]=1;
   int mask=side[s],maxp=s;
   for(size_t j=0;j<v.size();j++){
    int p=v[j];if(gap[p]>gap[maxp])maxp=p;
    int x=p%nx,y=p/nx%ny;
    for(int q:{x?p-1:-1,x+1<nx?p+1:-1,y?p-nx:-1,y+1<ny?p+nx:-1,p-nx*ny,p+nx*ny}){
      if(q<0||q>=n||!cover[q]||seen[q])continue;
      mask|=side[q];seen[q]=1;v.push_back(q);
    }
   }
   if(mask&1&&gap[maxp]>sm){sm=gap[maxp];ws=maxp;}
   largest=max(largest,(int)v.size());
   if(mask==3)cb++;else if(mask==1)ci++;else if(mask==2)co++;else cn++;
  }
  double near=B==0?1:sqrt(3.)*(2+W-B)-.06-3.97*R;
  cout<<setprecision(8)<<"bounds "<<B<<" "<<tau<<" "<<arm<<" "<<R<<" "<<h<<" "<<pad<<" "<<8*R-sep<<" "<<near<<" "<<sm<<" "<<ci<<" "<<co<<" "<<cn<<" "<<cb<<" "<<largest;
  if(ws>=0){V p=pt(ws);cout<<" "<<p.x<<" "<<p.y<<" "<<p.z<<" "<<pick[ws].first<<" "<<pick[ws].second;}
  cout<<endl;
 }
};
int main(){
 ramp();
 for(auto k:vector<array<double,3>>{{0,0,0},{2.18,.39,.224},{2.18,.38,.224},{2.2,.36,.224},{2.22,.34,.224},{2.24,.331,.224},{2.26,.31,.224},{2.28,.30,.224},{2.29,.292,.224},{2.22,.39,.224},{2.26,.39,.224},{2.29,.39,.224},{2.20,.315,.11},{2.23,.29,.11},{2.26,.27,.11},{2.28,.26,.11},{2.28,.245,.01}}){
  B=k[0];tau=k[1];arm=k[2];
  double hi=B==0?.28985:min(.28985,(sqrt(3.)*(2+W-B)-.06)/3.97);
  for(double r:{.2541,.5*(.2541+hi),hi}){
   R=r;Scan g;g.run(.035,.003);
  }
 }
}
