"""Build the whole piecewise-affine-in-time physical family and certify Bézier chart/focal inequalities on actual material slabs."""
from pathlib import Path
import subprocess
import hashlib
import numpy as np
from scipy.ndimage import spline_filter
import graph
import atlas

CPP=r'''
#define main inherited_spine_interval
#include "core.hpp"
#undef main
#include <numeric>
using V=array<I,3>;
struct Box{V p;};struct Node{V p;int lo,hi,L=-1,R=-1;};
vector<Box> leaf;vector<Node> tree;
int build(int lo,int hi){
    V p=leaf[lo].p;for(int j=lo+1;j<hi;j++)for(int k=0;k<3;k++)p[k]=hull(p[k],leaf[j].p[k]);
    int me=tree.size();tree.push_back({p,lo,hi});if(hi-lo<=12)return me;
    int k=0;for(int i=1;i<3;i++)if(p[i].h-p[i].l>p[k].h-p[k].l)k=i;
    int mididx=(lo+hi)/2;nth_element(leaf.begin()+lo,leaf.begin()+mididx,leaf.begin()+hi,[&](auto&a,auto&b){return mid(a.p[k])<mid(b.p[k]);});
    int l=build(lo,mididx),r=build(mididx,hi);tree[me].L=l;tree[me].R=r;return me;
}
double upper(V a,V b){I z=0;for(int k=0;k<3;k++)z=z+sq(a[k]-b[k]);return z.h;}
long long checked=0,terminal=0;double largest=0;
bool accept(int i,int j,double budget){
    auto &a=tree[i];auto &b=tree[j];checked++;
    double test=upper(a.p,b.p);if(test<=budget){largest=max(largest,test);return true;}
    if(a.L<0&&b.L<0){
        for(int k=a.lo;k<a.hi;k++)for(int l=b.lo;l<b.hi;l++){terminal++;double t=upper(leaf[k].p,leaf[l].p);if(t>budget)return false;largest=max(largest,t);}return true;
    }
    if(i==j)return accept(a.L,a.L,budget)&&accept(a.L,a.R,budget)&&accept(a.R,a.R,budget);
    if(a.L>=0&&(b.L<0||a.hi-a.lo>=b.hi-b.lo))return accept(a.L,j,budget)&&accept(a.R,j,budget);
    return accept(i,b.L,budget)&&accept(i,b.R,budget);
}

using P=array<array<V,6>,6>;
struct Slab {P ends[2];};
constexpr int n=81,m=73;
long long tested=0,certified=0,pending=0,split_count[3]{};
double min_det=1e100;
I r; bool is_chart=false; double chart_det=1e300,chart_norm=0;
V addv(const V&a,const V&b){V c;for(int i=0;i<3;i++)c[i]=a[i]+b[i];return c;}
V subv(const V&a,const V&b){V c;for(int i=0;i<3;i++)c[i]=a[i]-b[i];return c;}
V scalev(I s,const V&a){V c;for(int i=0;i<3;i++)c[i]=s*a[i];return c;}
V cross3(V a,V b){V z;for(int i=0;i<3;i++)z[i]=a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3];return z;}
I dot3(V a,V b){I c=0;for(int i=0;i<3;i++)c=c+a[i]*b[i];return c;}
I length_sq(V a){I c=0;for(auto x:a)c=c+sq(x);return c;}
V midvec(V v){for(auto &x:v)x=I(mid(x));return v;}
void cover(V &a,V b){for(int i=0;i<3;i++)a[i]=hull(a[i],b[i]);}
int wrap(int i,int n){return (i+n)%n;}
I cv[6][6];
long long poweri(int a,int k){long long p=1;for(int i=0;i<k;i++)p*=a;return p;}
void setup(){
    const int choose[7]={1,6,15,20,15,6,1};
    for(int k=0;k<=5;k++)for(int l=0;l<=5;l++){
        int total=0;for(int j=0;j<=5-l;j++){
            int b=5-l-j;
            total+=(j%2?-1:1)*choose[j]*poweri(b,5-k)*poweri(b+1,k);
        }
        cv[k][l]=total==0?I(0):I(total)/120;
    }
}
vector<P> loadphase(int t){
    ifstream f(is_chart?"world/registered-chart-spline-sites.bin":"world/world-time-spline-sites.bin",ios::binary);
    f.seekg((long long)t*n*m*3*sizeof(double));
    vector<V> A(n*m);
    for(auto &v:A)for(auto &p:v){double a;f.read((char*)&a,sizeof a);if(!f||!isfinite(a))throw 4;p=I(a);}
    vector<P> patches(n*m);
    for(int i=0;i<n;i++)for(int j=0;j<m;j++){
        V B[6][6]{};
        for(int u=0;u<=5;u++)for(int b=0;b<=5;b++)for(int a=0;a<=5;a++){
            auto &x=A[wrap(i+a-2,n)*m+wrap(j+b-2,m)];
            if(cv[u][a].h!=0)B[u][b]=addv(B[u][b],scalev(cv[u][a],x));
        }
        for(int u=0;u<=5;u++)for(int v=0;v<=5;v++)for(int b=0;b<=5;b++)
            if(cv[v][b].h!=0)patches[i*m+j][u][v]=addv(patches[i*m+j][u][v],scalev(cv[v][b],B[u][b]));
    }return patches;
}
void divide_curve(const array<V,6>&c,array<V,6>&lo,array<V,6>&hi){
    auto q=c;for(int k=0;k<=5;k++){lo[k]=q[0];hi[5-k]=q[5-k];for(int h=0;h<5-k;h++)q[h]=scalev(.5,addv(q[h],q[h+1]));}
}
void divideP(const P&p,P &l,P &h,int dim){
    for(int j=0;j<=5;j++){array<V,6> a,c,d;for(int i=0;i<=5;i++)a[i]=dim==0?p[i][j]:p[j][i];
        divide_curve(a,c,d);for(int i=0;i<=5;i++){if(dim==0){l[i][j]=c[i];h[i][j]=d[i];}else{l[j][i]=c[i];h[j][i]=d[i];}}
    }
}
void divideS(const Slab &q,Slab &l,Slab &h,int d){
    if(d<2){for(int i=0;i<2;i++)divideP(q.ends[i],l.ends[i],h.ends[i],d);return;}
    l.ends[0]=q.ends[0];h.ends[1]=q.ends[1];
    for(int i=0;i<=5;i++)for(int j=0;j<=5;j++)
        l.ends[1][i][j]=h.ends[0][i][j]=scalev(.5,addv(q.ends[0][i][j],q.ends[1][i][j]));
}
array<V,5> jets(const P &q){
    array<V,5> a{};bool ready[5]{};
    auto take=[&](int i,V p){if(ready[i])cover(a[i],p);else{ready[i]=true;a[i]=p;}};
    for(int i=0;i<=5;i++)for(int j=0;j<=5;j++){
        if(i<5)take(0,scalev(5,subv(q[i+1][j],q[i][j])));
        if(j<5)take(1,scalev(5,subv(q[i][j+1],q[i][j])));
        if(i<4)take(2,scalev(20,subv(subv(q[i+2][j],q[i+1][j]),subv(q[i+1][j],q[i][j]))));
        if(i<5&&j<5)take(3,scalev(25,subv(subv(q[i+1][j+1],q[i][j+1]),subv(q[i+1][j],q[i][j]))));
        if(j<4)take(4,scalev(20,subv(subv(q[i][j+2],q[i][j+1]),subv(q[i][j+1],q[i][j]))));
    }return a;
}
bool positive(array<V,5> W){
    // A fixed invertible material basis at the interval midpoint avoids cancellation on nearly parallel tangents.
    auto t=midvec(W[0]),v=midvec(W[1]);double t2=mid(length_sq(t)),x=mid(dot3(v,t))/t2;
    if(!(t2>0)||!isfinite(x))return false;
    double aa=1/sqrt(t2),vv=mid(length_sq(subv(v,scalev(x,t))));
    if(!(vv>0))return false;
    double bb=1/sqrt(vv);
    V e=scalev(aa,W[0]),f=scalev(bb,subv(W[1],scalev(x,W[0])));
    V h[3]={scalev(I(aa)*I(aa),W[2]),scalev(I(aa)*I(bb),subv(W[3],scalev(x,W[2]))),
        scalev(I(bb)*I(bb),addv(subv(W[4],scalev(I(2)*I(x),W[3])),scalev(I(x)*I(x),W[2])))};
    V raw=cross3(e,f);I J2=length_sq(raw);if(J2.l<=0)return false;
    V N=scalev(I(1)/root(J2),raw);I g0=length_sq(e),g1=dot3(e,f),g2=length_sq(f);
    auto e0=midvec(e),f0=midvec(f);
    I b[3];for(int k=0;k<3;k++){
        // Subtract exact tangent multiples before normal projection. The coefficients need not be exact projections.
        double c1=mid(dot3(e0,midvec(h[k]))),c2=mid(dot3(f0,midvec(h[k])));
        b[k]=dot3(N,subv(subv(h[k],scalev(c1,e)),scalev(c2,f)));
    }
    double worst=1e100;for(int s:{-1,1}){
        I a=g0+s*r*b[0],c=g2+s*r*b[2],b1=g1+s*r*b[1],det=a*c-sq(b1);
        if(a.l<=0||c.l<=0||det.l<=0)return false;
        worst=min(worst,det.l);
    }
    min_det=min(min_det,worst);return true;
}
void chase(const Slab &s,array<int,3> depth,int maxcalls,int slab,int patch,long long address,int level,ofstream&left){
    tested++;
    auto lw=jets(s.ends[0]),up=jets(s.ends[1]);double drtime=0,drspace=0;
    for(int k=0;k<5;k++)for(int j=0;j<3;j++){
        double sc= k==0||k==1 ? 1.:14.;
        drtime=max(drtime,sc*abs(mid(lw[k][j])-mid(up[k][j])));
        drspace=max(drspace,sc*max(lw[k][j].h-lw[k][j].l,up[k][j].h-up[k][j].l));
    }
    for(int k=0;k<5;k++)cover(lw[k],up[k]);
    if(is_chart){
        double hu=ldexp(1.,-depth[0]),hv=ldexp(1.,-depth[1]);
        V u=scalev(I(n)/I(hu),lw[0]),v=scalev(I(m)/I(hv),lw[1]);u[0]=u[0]+1;v[1]=v[1]+1;
        I det=u[0]*v[1]-u[1]*v[0];
        if(det.l>0){chart_det=min(chart_det,det.l);chart_norm=max(chart_norm,sqrt(max(1e-270,(length_sq(u)+length_sq(v)).h))*(1+1e-14));certified++;return;}
    }else if(positive(lw)){certified++;return;}
    int d=depth[0]<=depth[1]?0:1;
    if(drtime>.55*drspace&&depth[2]<7)d=2;
    if(depth[d]>=7||level>=16||tested>=maxcalls){
        pending++;left<<slab<<" "<<patch<<" "<<level<<" "<<address<<"\n";return;
    }
    Slab l,h;divideS(s,l,h,d);depth[d]++;split_count[d]++;
    chase(l,depth,maxcalls,slab,patch,address*8+2*d,level+1,left);
    chase(h,depth,maxcalls,slab,patch,address*8+2*d+1,level+1,left);
}
int main(int argc,char**argv){
    setup();is_chart=string(argv[4])=="chart";int first=atoi(argv[1]),last=atoi(argv[2]),maxcalls=atoi(argv[3]);auto old=loadphase(first);
    r=I(2659)/10000;
    if(first==0&&!is_chart){
        leaf.reserve(old.size()*36);
        for(auto &p:old)for(auto &row:p)for(auto &v:row)leaf.push_back({v});
        build(0,leaf.size());I cap;bool ok=false;for(int v=2657;v<=2675&&!ok;v++){
            cap=I(v)/1000;ok=accept(0,0,sq(cap).l);if(ok)r=I(v)/10000;
        }if(!ok)throw 31;ofstream rad("world/certified-spline-radius.txt");rad<<setprecision(17)<<r.h<<" "<<cap.h<<"\n";rad.close();
        cout<<"continuous initial quintic D at most "<<setprecision(17)<<cap.h<<" enclosing all "<<leaf.size()<<" Bernstein control vectors"<<endl;
    }
    string part=is_chart?"chart":"spatial";
    ofstream left("world/remaining-continuous-"+part+"-boxes-"+to_string(first)+".txt");
    ofstream audit("world/continuous-"+part+"-coverage.txt");
    audit<<setprecision(17);
    long long remaining=0;
    for(int t=first;t<last;t++){
        auto next=loadphase(t+1);tested=certified=pending=0;min_det=1e100;fill_n(split_count,3,0);
        for(int i=0;i<n*m;i++){
            Slab s;s.ends[0]=old[i];s.ends[1]=next[i];chase(s,{0,0,0},maxcalls,t,i,0,0,left);
        }
        remaining+=pending;if(t==63&&!is_chart){
            int a=0,b=0;double best=0;int ai=0,bi=0;
            for(int i=0;i<47;i++){a=i*(n*m/47);for(int k=0;k<6;k++){
                double mx=-1.;for(int j=0;j<n*m;j++){auto z=subv(next[a][0][0],next[j][0][0]);double d=0;
                    for(auto c:z)d+=mid(c)*mid(c);if(d>mx){mx=d;b=j;}}
                I ds=length_sq(subv(next[a][0][0],next[b][0][0]));if(ds.l>best){best=ds.l;ai=a;bi=b;}a=b;
            }}audit<<"terminal_bounds "<<ai<<" "<<bi<<" "<<root(I(best)).l<<"\n";
          }
          audit<<t<<" "<<tested<<" "<<certified<<" "<<pending<<" "<<min_det<<" "<<chart_det<<" "<<chart_norm<<"\n";audit.flush();
          old=move(next);cout<<part<<" continuous time slab "<<t<<" tested "<<tested<<" positive leaves "<<certified
          <<" remaining "<<pending<<" splits "<<split_count[0]<<" "<<split_count[1]<<" "<<split_count[2]<<" lower determinant "<<min_det<<endl;
    }
    cout<<part<<" total remaining "<<remaining<<" chart determinant bound "<<chart_det<<" chart upper differential "<<chart_norm<<endl;
    return 0;
}'''

def filter_sites(x):
    return np.stack([spline_filter(t,order=5,mode='grid-wrap') for t in x.transpose(2,0,1)],axis=-1)

def main():
    out=Path('world');out.mkdir(exist_ok=True);family=atlas.Family(Path('previous'))
    a=out/'world-time-spline-sites.bin';b=out/'registered-chart-spline-sites.bin'
    with a.open('wb') as fw,b.open('wb') as fc:
        for t in np.linspace(0,1,65):
            raw,shift=family.at(float(t));P=raw.P;n,m=P.shape
            pos=np.stack(np.meshgrid(np.arange(n)/n+1/8,np.arange(m)/m,indexing='ij'),axis=-1)
            displacement=P.U-pos;displacement=displacement-displacement[0,0]-shift
            au=graph.weights(n,2*np.pi*np.arange(81)/81,0);av=graph.weights(m,2*np.pi*np.arange(73)/73,0)
            disp=np.einsum('ai,ijd,bj->abd',au,displacement,av,optimize=True)
            disp=np.concatenate([disp,np.zeros(disp.shape[:2]+(1,))],axis=-1)
            fw.write(filter_sites(raw.X).astype('<f8').tobytes())
            fc.write(filter_sites(disp).astype('<f8').tobytes())
    for p in (a,b):print(p.name,p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
    Path('finite.cpp').write_text(CPP)
    subprocess.run(['g++','-std=c++17','-O3','-ffp-contract=off','-fno-fast-math','finite.cpp','-o','finite'],check=True)
    subprocess.run(['./finite','0','64','30000','chart'],check=True)
    subprocess.run(['./finite','0','64','115000','spatial'],check=True)

if __name__=='__main__':main()
