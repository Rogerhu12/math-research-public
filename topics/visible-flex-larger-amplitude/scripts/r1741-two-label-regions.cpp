// Two-label forbidden regions from the full moving polar arm and upper disks.
#include <bits/stdc++.h>
using namespace std;
constexpr double Pi=3.14159265358979323846, tau=.39, B=2.18, R=.286;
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
  V p0={1.749,0},p1=V{B,.224}.rot(-tau),p2=V{B,0}.rot(-tau);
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
 void run(double t,double h,double pad){
  vector<Mark>a=marks(t);
  int nx=ceil(1.7/h),ny=ceil(3/h),nz=ceil(1.7/h),n=nx*ny*nz;
  vector<char> cover(n),side(n),seen(n);
  vector<pair<short,short>> pick(n);
  vector<Shot> cand;
  auto pt=[&](int l){return V{(l%nx)*h,(l/nx%ny)*h-1.5,(l/nx/ny)*h-.35};};
  double worst=-1.e9;
  int count=0,active=0,pi=0,pj=0;
  for(int l=0;l<n;l++){
   V x=pt(l);cand.clear();
   for(int i=0;i<m;i++){
    V v=(x-a[i].p)*(1/R);
    double d2=v.sq();
    if(d2>=8)continue;
    double z=v.dot(a[i].n);
    if(1+d2-2*abs(z)<pow(1-pad/R,2))side[l]|=z>0?1:2;
    double u=upper(v,d2,z,pad/R);
    if(u<10)cand.push_back({i,u});
   }
   bool ok=false;
   for(auto b:cand){
    for(auto c:cand){
      if(c.i>=b.i)break;
      double e=far[b.i][c.i]-b.d-c.d;
      if(e>worst){worst=e;pi=b.i;pj=c.i;}
      if(e>.0003){ok=true;pick[l]={b.i,c.i};break;}
    }
    if(ok)break;
   }
   if(ok){cover[l]=1;count++;active+=!side[l];}
  }
  int largest=0,ci=0,co=0,cb=0,cn=0;
  vector<int> path(n,-1),v;
  for(int s=0;s<n;s++)if(cover[s]&&!seen[s]){
   v.clear();v.push_back(s);seen[s]=1;
   V lo=pt(s),hi=lo;int mask=side[s],in=-1,out=-1;
   for(size_t j=0;j<v.size();j++){
    int p=v[j];V w=pt(p);
    lo={min(lo.x,w.x),min(lo.y,w.y),min(lo.z,w.z)};
    hi={max(hi.x,w.x),max(hi.y,w.y),max(hi.z,w.z)};
    if(side[p]&1)in=p;
    if(side[p]&2)out=p;
    int x=p%nx,y=p/nx%ny;
    for(int q:{x?p-1:-1,x+1<nx?p+1:-1,y?p-nx:-1,y+1<ny?p+nx:-1,p-nx*ny,p+nx*ny}){
      if(q<0||q>=n||!cover[q]||seen[q])continue;
      path[q]=p;mask|=side[q];seen[q]=1;v.push_back(q);
    }
   }
   largest=max(largest,(int)v.size());
   if(mask==3)cb++;else if(mask==1)ci++;else if(mask==2)co++;else cn++;
   if(mask==3&&cb<3){
    cout<<"candidate "<<t<<" "<<h<<" "<<pad<<" "<<v.size();
    for(int k:{in,out}){int j=0;for(int p=k;p>=0;p=path[p]){
     if(j++%5==0){V w=pt(p);cout<<" ("<<w.x<<","<<w.y<<","<<w.z<<","<<pick[p].first<<","<<pick[p].second<<")";}
    }cout<<" /";}cout<<endl;
   }
   if(v.size()>150&&pad>.01)cout<<"fields "<<t<<" "<<mask<<" "<<v.size()<<" "<<lo.x<<" "<<hi.x<<" "<<lo.y<<" "<<hi.y<<" "<<lo.z<<" "<<hi.z<<endl;
  }
  cout<<"bounds "<<t<<" "<<h<<" "<<pad<<" "<<count<<" "<<active<<" "<<ci<<" "<<co<<" "<<cn<<" "<<cb<<" "<<largest<<" "<<worst<<" "<<pi<<" "<<pj<<endl;
 }
};
int main(){
 ramp();Scan g;
 for(int k=0;k<=16;k++)g.run(.78*k/16,.035,.017505);
 for(int k=0;k<=8;k++)g.run(.78*k/8,.03,.003);
}
