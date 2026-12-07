// Rule out every short doubly normal chord on the embedded physical clock torus.
// Input disk data are outward binary32 cells from clock_torus_cells.py,
// ordered as [meridian][azimuth][R,T,Z,R_s,T_s,Z_s,Q_r,Q_t,Q_z,r,speed_s,speed_q][lo,hi].
// Compile without fast-math or floating-point contraction.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <limits>
#include <stdexcept>
#include <vector>
using namespace std;

struct I { double l=0,h=0; I(){} I(double a):l(a),h(a){} I(double a,double b):l(a),h(b){} };
double dn(double v){return nextafter(v,-INFINITY);} double up(double v){return nextafter(v,INFINITY);}
I operator+(I a,I b){return I(dn(a.l+b.l),up(a.h+b.h));}
I operator-(I a){return I(-a.h,-a.l);} I operator-(I a,I b){return a+(-b);}
I operator*(I a,I b){double p=a.l*b.l,q=a.l*b.h,r=a.h*b.l,s=a.h*b.h;return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
I operator/(I a,I b){if(b.l<=0)throw runtime_error("nonpositive divisor");return a*I(dn(1/b.h),up(1/b.l));}
I sq(I a){double x=a.l*a.l,y=a.h*a.h;return I(a.l<=0&&a.h>=0?0.:dn(min(x,y)),up(max(x,y)));}
I hull(I a,I b){return I(min(a.l,b.l),max(a.h,b.h));}
double mag(I a){return max(abs(a.l),abs(a.h));}
bool nz(I x){return x.l>0||x.h<0;}
const I pi(0x1.921fb54442d18p+1,0x1.921fb54442d19p+1);
const I reach=I(11)/I(40),diam=I(11)/I(20),C=I(181)/I(50),Amax=I(48)/I(1000);
struct Cell{array<I,12> v;};
struct Arc {int n=0,levels=0; vector<vector<Cell>> g;};
using V=array<I,3>;
V rotated_displacement(const Cell&a,const Cell&b,I co,I si){
 return {co*b.v[0]-si*b.v[1]-a.v[0],si*b.v[0]+co*b.v[1]-a.v[1],b.v[2]-a.v[2]};
}
I dotlocal(V d,const Cell&a,int j){return d[0]*a.v[j]+d[1]*a.v[j+1]+d[2]*a.v[j+2];}
struct Count {long long arc=0,dist=0,tan=0,fail=0,seen=0;double worst=1e30;int ai=0,bi=0,as=0,bs=0;};
struct Test {
 const Arc &a,&b;
 const vector<I>&pf;
 I co,si,delta,qLength;
 int ia,ib,N;
 Count&count;
 void visit(int al,int ai,int bl,int bi) {
    int ai0=ai<<al,ai1=(ai+1)<<al,bi0=bi<<bl,bi1=(bi+1)<<bl;
    if(ai0>=bi1)return;
    ++count.seen;
    I forward=pf[bi1]-pf[ai0],back=pf[N]-(pf[bi0]-pf[ai1]);
    if((C*(I(min(forward.h,back.h))+qLength)).h<pi.l){++count.arc;return;}
    const Cell&A=a.g[al][ai]; const Cell&B=b.g[bl][bi];
    I dr=B.v[9]-A.v[9],dz=B.v[2]-A.v[2];
    I d2=sq(dr)+sq(dz);
    if(d2.l>sq(diam).h){++count.dist;return;}
    V ab=rotated_displacement(A,B,co,si),ba=rotated_displacement(B,A,co,-si);
    if(nz(dotlocal(ab,A,3))||nz(dotlocal(ba,B,3))||
       nz(dotlocal(ab,A,6))||nz(dotlocal(ba,B,6))){++count.tan;return;}
    if(!al&&!bl){
      ++count.fail;if(d2.l<count.worst){count.worst=d2.l;count.ai=ia;count.bi=ib;count.as=ai;count.bs=bi;}return;
    }
    if(al>=bl&&al){visit(al-1,2*ai,bl,bi);visit(al-1,2*ai+1,bl,bi);}
    else{visit(al,ai,bl-1,2*bi);visit(al,ai,bl-1,2*bi+1);}
 }
};

int main(int argc,char**argv){
 if(argc!=4)return 2;
 const int N=atoi(argv[2]),M=atoi(argv[3]); if(N<64||(N&(N-1))||M<16||M%4)return 2;
 int lv=0;while((1<<lv)<N)++lv;
 int start=lv-6;
 // The exact clock is symmetric under theta -> theta+pi and (theta,u)->(-theta,-u).
 // For unordered points choose the one with smaller meridian index first,
 // then put its angular cell in [0,pi/2] by these symmetries.
 vector<int> wanted(M);
 for(int i=0;i<=M/4;++i)wanted[i]=1;
 int stride=0;while((I(2)*pi*I(stride)/I(M)-I(2)*pi/I(M)).l<=Amax.h)++stride;
 for(int i=0;i<=M/4;++i)for(int j=-stride;j<=stride;++j)wanted[(i+j+M)%M]=1;
 vector<Arc> arcs(M);
 for(int j=0;j<M;++j)if(wanted[j]){arcs[j].g.resize(start+1);arcs[j].g[0].resize(N);}
 FILE*f=fopen(argv[1],"rb");if(!f)throw runtime_error("missing cell cache");
 vector<float> buf(M*24);vector<I> pf(N+1);double maxq=0,minr=1e20;
 for(int i=0;i<N;++i){
   if(fread(buf.data(),sizeof(float),buf.size(),f)!=buf.size())throw runtime_error("truncated cache");
   double edge=0;
   for(int j=0;j<M;++j){
      for(int k=0;k<12;++k){int t=j*24+2*k; if(!isfinite(buf[t])||!isfinite(buf[t+1])||buf[t]>buf[t+1])throw runtime_error("invalid cell");
       if(wanted[j])arcs[j].g[0][i].v[k]=I(buf[t],buf[t+1]);}
      edge=max(edge,double(buf[j*24+21]));maxq=max(maxq,double(buf[j*24+23]));minr=min(minr,double(buf[j*24+18]));
   }
   pf[i+1]=pf[i]+I(edge)*I(2)*pi/I(N);
 }
 if(fgetc(f)!=EOF)throw runtime_error("extra cell data");fclose(f);
 if(minr<=.28)throw runtime_error("radial lower gate failed");
 for(int j=0;j<M;++j)if(wanted[j]){
   for(int l=1;l<=start;++l){auto &p=arcs[j].g[l-1],&d=arcs[j].g[l];d.resize(p.size()/2);
       for(size_t i=0;i<d.size();++i)for(int k=0;k<12;++k)d[i].v[k]=hull(p[2*i].v[k],p[2*i+1].v[k]);}
 }
 Count count;
 for(int j=0;j<=M/4;++j)for(int shift=-stride;shift<=stride;++shift){
   int k=(j+shift+M)%M;I delta=I(2)*pi/I(M)*I(shift-1,shift+1);
   delta.l=max(delta.l,-Amax.h);delta.h=min(delta.h,Amax.h);if(delta.l>delta.h)continue;
   double m=mag(delta);
   I err=I(m)*I(m)*I(m)/I(6);
   I si=delta+I(-err.h,err.h);I co((I(1)-I(m)*I(m)/I(2)).l,1.);
   Test t{arcs[j],arcs[k],pf,co,si,delta,I(maxq)*I(m),j,k,N,count};
   for(int i=0;i<(N>>start);++i)for(int h=i;h<(N>>start);++h)t.visit(start,i,start,h);
 }
 printf("grid %d %d leaves_arc %lld distance %lld tangent %lld unresolved %lld nodes %lld r_min %.17g q_speed %.17g",N,M,count.arc,count.dist,count.tan,count.fail,count.seen,minr,maxq);
 if(count.fail)printf(" worst_projected_d2 %.17g angular %d %d meridian %d %d",count.worst,count.ai,count.bi,count.as,count.bs);
 puts("");return count.fail?1:0;
}
