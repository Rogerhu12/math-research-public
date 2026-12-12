// Outward enclosures for both Loewner inequalities on an entire time and material box.
#define main inherited_spatial_test
#include "core.hpp"
#undef main
#include <atomic>
#include <ctime>
#include <cstdlib>
#include <sstream>
#include <string>
#include <unordered_map>
#include <omp.h>

using V2=array<I,2>;using V3=array<I,3>;using J2=array<V2,2>;using Tang=array<V3,2>;
struct Grid {int degree,nx,ny,dim,nt;vector<double> c;vector<I> sx,sy;};
struct Time {int j;I w;};
struct Box3 {double xl,xh,yl,yh,tl,th;};
struct Patch {double x,y,t,r,rt;array<double,4> m;};
struct Counter {long long visits=0,leaves=0,unresolved=0;bool bad=false;};
Grid physical;vector<Grid> shears;vector<Patch> patches;vector<double>wknots,cknots,cuts;
const double eps=.9375;long long stop_at;std::atomic<bool> counterexample(false);
I clip01(I v){return {max(0.,min(1.,v.l)),max(0.,min(1.,v.h))};}
I negpos(I v){return {max(0.,v.l),max(0.,v.h)};}
I fourth(I v){return sq(sq(v));}
int wrap_index(int j,int n){return (j%n+n)%n;}
Time within(const vector<double>&knots,double a,double b){
    int j=int(upper_bound(knots.begin(),knots.end(),a)-knots.begin())-1;
    j=max(0,min(j,int(knots.size())-2));
    if(a<knots[j]||b>knots[j+1])throw 11;
    return {j,clip01((I(a,b)-knots[j])/(I(knots[j+1])-knots[j]))};
}

array<I,6> weights(int degree,I u){
    array<I,6> prior{};prior[0]=I(1);
    for(int p=1;p<=degree;p++){
        array<I,6> next{};
        for(int j=0;j<=p;j++){
            I v(0);if(j>0)v=v+(I(p-j)+u)*prior[j-1];
            if(j<p)v=v+(I(j+1)-u)*prior[j];
            next[j]=clip01(v/I(p));
        }prior=next;
    }return prior;
}
double ctrl(const Grid&g,int k,int i,int j,int c){
    return g.c[((size_t(k)*g.nx+wrap_index(i,g.nx))*g.ny+wrap_index(j,g.ny))*g.dim+c];
}
I control(const Grid&g,int k,int i,int j,int c,int dx,int dy){
    size_t pos=((size_t(k)*g.nx+wrap_index(i,g.nx))*g.ny+wrap_index(j,g.ny))*g.dim+c;
    if(dx&&!g.sx.empty())return g.sx[pos];if(dy&&!g.sy.empty())return g.sy[pos];
    I a=ctrl(g,k,i,j,c);
    if(dx)return I(g.nx)*(a-ctrl(g,k,i-1,j,c));
    if(dy)return I(g.ny)*(a-ctrl(g,k,i,j-1,c));
    return a;
}
I lerp(I a,I b,I w){
    if(w.h==0)return a;if(w.l==1)return b;
    return both(hull(a,b),a+w*(b-a));
}
V3 eval_cell(const Grid&g,int i,int j,I u,I v,Time time,int dx,int dy){
    int px=g.degree-dx,py=g.degree-dy;
    int ix=i-(g.degree-1)/2+dx,jy=j-(g.degree-1)/2+dy;
    auto x=weights(px,u),y=weights(py,v);V3 value{};
    for(int h=0;h<g.dim;h++){
        auto get=[&](int c,int d){
            I a=control(g,time.j,ix+c,jy+d,h,dx,dy);
            if(time.w.h==0)return a;
            return lerp(a,control(g,time.j+1,ix+c,jy+d,h,dx,dy),time.w);
        };
        I anchor=I(mid(get(px/2,py/2))),sum=0,range;bool first=true;
        for(int a=0;a<=px;a++){
            I col=0;for(int b=0;b<=py;b++){
                I c=get(a,b);range=first?c:hull(range,c);first=false;
                col=col+y[b]*(c-anchor);
            }sum=sum+x[a]*col;
        }
        value[h]=both(anchor+sum,range);
    }return value;
}
V3 evaluate(const Grid&g,V2 coord,Time time,int dx,int dy){
    I x=coord[0]*g.nx,y=coord[1]*g.ny;V3 h;bool init=false;
    int xmin=int(floor(x.l)),xmax=int(floor(x.h)),ymin=int(floor(y.l)),ymax=int(floor(y.h));
    for(int i=xmin;i<=xmax;i++)for(int j=ymin;j<=ymax;j++){
        I u=x-i,v=y-j;if(u.h<0||u.l>1||v.h<0||v.l>1)continue;
        auto q=eval_cell(g,i,j,clip01(u),clip01(v),time,dx,dy);
        if(!init)h=q;
        else for(int k=0;k<g.dim;k++)h[k]=hull(h[k],q[k]);init=true;
    }
    if(!init)throw 12;return h;
}
void material_disk(const Patch&p,I time,V2&x,J2&A){
    I w=negpos(1-sq((time-p.t)/p.rt));if(w.h==0)return;w=fourth(w);
    // Enumerate centers on the covering plane. At most one translated support is active at a point.
    int lx=int(floor(x[0].l-p.x))-1,hx=int(ceil(x[0].h-p.x))+1;
    int ly=int(floor(x[1].l-p.y))-1,hy=int(ceil(x[1].h-p.y))+1;
    V2 disp;J2 J;bool live=false;
    for(int i=lx;i<=hx;i++)for(int j=ly;j<=hy;j++){
        V2 d={x[0]-(I(p.x)+i),x[1]-(I(p.y)+j)};
        I h=clip01(1-(sq(d[0])+sq(d[1]))/sq(I(p.r)));if(h.h==0)continue;
        I f=w*fourth(h),df=-8*w*sq(h)*h/sq(I(p.r));V2 md;
        for(int b=0;b<2;b++){
            md[b]=p.m[2*b]*d[0]+p.m[2*b+1]*d[1];
            I v=f*md[b];disp[b]=live?hull(disp[b],v):v;
        }
        for(int a=0;a<2;a++)for(int b=0;b<2;b++){
            I v=I(a==b)+f*p.m[2*b+a]+df*d[a]*md[b];J[a][b]=live?hull(J[a][b],v):v;
        }live=true;
    }
    if(!live)return;
    J2 old=A;for(int a=0;a<2;a++)for(int b=0;b<2;b++)A[a][b]=old[a][0]*J[0][b]+old[a][1]*J[1][b];
    for(int k=0;k<2;k++)x[k]=x[k]+disp[k];
}
void registration(V2&x,J2&A,I t,Time tc){
    for(const auto&p:patches)material_disk(p,t,x,A);
    for(size_t h=0;h<shears.size();h++){
        const auto&g=shears[h];int k=h%2;I val=evaluate(g,x,tc,0,0)[0];
        V2 der={evaluate(g,x,tc,1,0)[0],evaluate(g,x,tc,0,1)[0]};
        for(int i=0;i<2;i++)A[i][k]=A[i][k]+der[0]*A[i][0]+der[1]*A[i][1];
        x[k]=x[k]+val;
    }
}
I ip(const V3&a,const V3&b){I c=0;for(int i=0;i<3;i++)c=c+a[i]*b[i];return c;}
I norm2(const V3&a){return sq(a[0])+sq(a[1])+sq(a[2]);}
Tang whiten(Tang T,double aa,double c,double bb){
    Tang v;for(int k=0;k<3;k++){v[0][k]=aa*T[0][k];v[1][k]=bb*(T[1][k]-c*T[0][k]);}return v;
}
bool pd(I a,I b,I c){return a.l>0&&c.l>0&&(a*c-sq(b)).l>0;}
struct BadDirection{double side,aa,c,bb,v,w,upper;};
thread_local BadDirection bad_jet{};
bool negative_direction(I a,I b,I c,double side,double aa0,double c0,double bb0){
    auto save=[&](double x,double y,double upper){bad_jet={side,aa0,c0,bb0,x,y,upper};return true;};
    if(a.h<0)return save(1,0,a.h);if(c.h<0)return save(0,1,c.h);
    double aa=mid(a),bb=mid(b),cc=mid(c);
    // A floating vector defines fixed real dyadic test coefficients; only its interval quadratic form is tested.
    double v=1.,w=0.;if(abs(bb)>0){double lam=(aa+cc-hypot(aa-cc,2*bb))/2;v=bb;w=lam-aa;}
    double h=(I(v)*v*a+2*I(v)*w*b+I(w)*w*c).h;return h<0&&save(v,w,h);
}
Tang initial_tang(V2 q){
    double dx=q[0].h-q[0].l,dy=q[1].h-q[1].l;
    auto compute=[&](){return Tang{evaluate(physical,q,{0,I(0)},1,0),evaluate(physical,q,{0,I(0)},0,1)};};
    if(dx<=0x1p-29||dy<=0x1p-29)return compute();
    auto a=uint64_t(llround((1+q[0].l)/dx)),b=uint64_t(llround((1+q[1].l)/dy));uint64_t key=(a<<32)|b;
    thread_local unordered_map<uint64_t,Tang> cache;
    auto hit=cache.find(key);if(hit!=cache.end())return hit->second;
    Tang t=compute();if(cache.size()<350000)cache.emplace(key,t);return t;
}
int classify(Box3 b){
    V2 q={I(b.xl,b.xh),I(b.yl,b.yh)},z=q;J2 A={V2{1,0},V2{0,1}};
    Time tc=within(cknots,b.tl,b.th),tw=within(wknots,b.tl,b.th);
    registration(z,A,I(b.tl,b.th),tc);
    if(z[0].h-z[0].l>.18||z[1].h-z[1].l>.18)return 0;
    Tang o=initial_tang(q);
    Tang h={evaluate(physical,z,tw,1,0),evaluate(physical,z,tw,0,1)},e;
    for(int i=0;i<2;i++)for(int k=0;k<3;k++)e[i][k]=A[i][0]*h[0][k]+A[i][1]*h[1][k];
    V3 u=o[0],v=o[1];for(int k=0;k<3;k++){u[k]=mid(u[k]);v[k]=mid(v[k]);}
    double a=mid(norm2(u));if(!(a>0))return 0;double c=mid(ip(u,v))/a;
    V3 w;for(int k=0;k<3;k++)w[k]=v[k]-c*u[k];double f=mid(norm2(w));if(!(f>0))return 0;
    double aa=1/sqrt(a),bb=1/sqrt(f);o=whiten(o,aa,c,bb);e=whiten(e,aa,c,bb);
    I g[3]={norm2(o[0]),ip(o[0],o[1]),norm2(o[1])},j[3]={norm2(e[0]),ip(e[0],e[1]),norm2(e[1])},lo[3],hi[3];
    for(int k=0;k<3;k++){lo[k]=j[k]-(1-eps)*g[k];hi[k]=(1+eps)*g[k]-j[k];}
    if(pd(lo[0],lo[1],lo[2])&&pd(hi[0],hi[1],hi[2]))return 1;
    if(negative_direction(lo[0],lo[1],lo[2],-1,aa,c,bb)||negative_direction(hi[0],hi[1],hi[2],1,aa,c,bb))return -1;
    return 0;
}

void read_values(ifstream&f,vector<double>&v,size_t n){
    v.resize(n);f.read(reinterpret_cast<char*>(v.data()),static_cast<streamsize>(n*sizeof(double)));
    if(!f)throw 22;for(double x:v)if(!isfinite(x))throw 23;
}
void prepare_slopes(Grid&g){
    g.sx.resize(g.c.size());g.sy.resize(g.c.size());
    #pragma omp parallel for num_threads(2)
    for(int t=0;t<g.nt;t++)for(int i=0;i<g.nx;i++)for(int j=0;j<g.ny;j++)for(int c=0;c<g.dim;c++){
        size_t k=((size_t(t)*g.nx+i)*g.ny+j)*g.dim+c;
        g.sx[k]=g.nx*(I(g.c[k])-ctrl(g,t,i-1,j,c));g.sy[k]=g.ny*(I(g.c[k])-ctrl(g,t,i,j-1,c));
    }
}
void load_data(){
    ifstream m("metric-input.meta");int nt,n,mv,ct,nc,mc,nlayers,np;
    if(!(m>>nt>>n>>mv>>ct>>nc>>mc>>nlayers>>np)||nt<2||ct<2||nlayers<1||np<0)throw 24;
    ifstream raw("metric-input.bin",ios::binary);
    read_values(raw,wknots,nt);read_values(raw,cknots,ct);
    physical={5,n,mv,3,nt,{}};read_values(raw,physical.c,size_t(nt)*n*mv*3);
    for(int i=0;i<2*nlayers;i++){
        Grid g{3,nc,mc,1,ct,{}};read_values(raw,g.c,size_t(ct)*nc*mc);shears.push_back(std::move(g));
    }
    for(int h=0;h<np;h++){
        vector<double> p;read_values(raw,p,9);
        if(p[3]<=0||p[3]>=.5||p[4]<=0||p[4]>p[2])throw 25;
        patches.push_back({p[0],p[1],p[2],p[3],p[4],{p[5],p[6],p[7],p[8]}});
    }
    if(raw.peek()!=ifstream::traits_type::eof())throw 26;
    if(!is_sorted(wknots.begin(),wknots.end())||!is_sorted(cknots.begin(),cknots.end())||
       wknots.front()!=0||cknots.front()!=0||wknots.back()!=1||cknots.back()!=1)throw 27;
    prepare_slopes(physical);for(auto&g:shears)prepare_slopes(g);
    cuts=wknots;cuts.insert(cuts.end(),cknots.begin(),cknots.end());sort(cuts.begin(),cuts.end());
    cuts.erase(unique(cuts.begin(),cuts.end()),cuts.end());
}
void pending(ofstream&rest,Box3 b,Counter&c){
    double v[]={b.xl,b.xh,b.yl,b.yh,b.tl,b.th};
    rest.write(reinterpret_cast<const char*>(v),sizeof(v));c.unresolved++;
}
bool visit(Box3 b,Counter&c,ofstream&rest,ofstream&bad,int depth){
    if(counterexample.load()||std::time(nullptr)>=stop_at||c.visits>=6000000){pending(rest,b,c);return false;}
    c.visits++;int s=(b.xh-b.xl>.03125||b.yh-b.yl>.03125)?0:classify(b);
    if(s==1){c.leaves++;return true;}
    if(s<0){
        bad<<setprecision(17)<<b.xl<<" "<<b.xh<<" "<<b.yl<<" "<<b.yh<<" "<<b.tl<<" "<<b.th<<" "<<bad_jet.side<<" "<<bad_jet.aa<<" "<<bad_jet.c<<" "<<bad_jet.bb<<" "<<bad_jet.v<<" "<<bad_jet.w<<" "<<bad_jet.upper<<"\n";
        c.bad=true;counterexample.store(true);pending(rest,b,c);return false;
    }
    if(depth>=30){pending(rest,b,c);return false;}
    int dim=b.xh-b.xl>=b.yh-b.yl?0:1;
    if(depth>=8&&depth%4==0&&b.th-b.tl>0x1p-26)dim=2;
    Box3 left=b,right=b;
    if(dim==0){left.xh=right.xl=(b.xl+b.xh)*.5;}
    else if(dim==1){left.yh=right.yl=(b.yl+b.yh)*.5;}
    else{left.th=right.tl=(b.tl+b.th)*.5;}
    if((dim==0&&!(b.xl<left.xh&&left.xh<b.xh))||(dim==1&&!(b.yl<left.yh&&left.yh<b.yh))||(dim==2&&!(b.tl<left.th&&left.th<b.th))){pending(rest,b,c);return false;}
    const bool a=visit(left,c,rest,bad,depth+1),d=visit(right,c,rest,bad,depth+1);return a&&d;
}

void audit(){
    ifstream f("metric-audit-sites.txt");ofstream o("metric-audit-intervals.txt");o<<setprecision(17);
    double a,b,t;while(f>>a>>b>>t){
        V2 q={I(a),I(b)},z=q;J2 A={V2{1,0},V2{0,1}};
        auto tc=within(cknots,t,t),tw=within(wknots,t,t);registration(z,A,I(t),tc);
        Tang h={evaluate(physical,z,tw,1,0),evaluate(physical,z,tw,0,1)};
        for(int i=0;i<2;i++)for(int k=0;k<3;k++){
            I x=A[i][0]*h[0][k]+A[i][1]*h[1][k];o<<x.l<<" "<<x.h<<" ";
        }o<<"\n";
    }
}
int main(int argc,char**argv){
    if(argc!=2)return 2;load_data();
    if(string(argv[1])=="audit"){audit();return 0;}
    stop_at=atoll(argv[1]);vector<int> jobs;
    // Start with both endpoints and with scattered interior intervals, then exhaust the same partition.
    int nslab=int(cuts.size())-1;
    auto add=[&](int k){if(k>=0&&k<nslab&&find(jobs.begin(),jobs.end(),k)==jobs.end())jobs.push_back(k);};
    add(nslab-1);add(0);for(int d:{2,4,8,16,32,64})for(int j=1;j<d;j+=2)add(j*nslab/d);
    for(int j=0;j<nslab;j++)add(j);
    vector<Counter> total(nslab);vector<vector<Box3>> prior(nslab);
    ifstream seed("resume-registered-boxes.bin",ios::binary);bool resume=bool(seed);
    if(resume)for(int j=0;j<nslab;j++){
        int64_t count=0;seed.read(reinterpret_cast<char*>(&count),sizeof(count));
        if(!seed||count<0||count>100000000)throw 31;
        for(int64_t k=0;k<count;k++){
            array<double,6>a;seed.read(reinterpret_cast<char*>(a.data()),6*sizeof(double));
            if(!seed||!(0<=a[0]&&a[0]<a[1]&&a[1]<=1&&0<=a[2]&&a[2]<a[3]&&a[3]<=1&&cuts[j]<=a[4]&&a[4]<a[5]&&a[5]<=cuts[j+1]))throw 32;
            prior[j].push_back({a[0],a[1],a[2],a[3],a[4],a[5]});
        }
    }
    if(resume&&seed.peek()!=ifstream::traits_type::eof())throw 33;
    #pragma omp parallel for schedule(dynamic,1) num_threads(2)
    for(int h=0;h<nslab;h++){
        int j=jobs[h];string root="world/metric-cover-"+to_string(j);
        ofstream rest(root+".bin",ios::binary),bad(root+"-violations.txt");
        Counter&c=total[j];
        if(resume){for(const auto&box:prior[j])visit(box,c,rest,bad,0);}
        else if(counterexample.load()||std::time(nullptr)>=stop_at){
            pending(rest,{0,1,0,1,cuts[j],cuts[j+1]},c);
        }else{
            constexpr int n=64;
            for(int i=0;i<n;i++)for(int k=0;k<n;k++)
                visit({double(i)/n,double(i+1)/n,double(k)/n,double(k+1)/n,cuts[j],cuts[j+1]},c,rest,bad,0);
        }
        #pragma omp critical
        {cout<<"actual full registered tensor interval "<<j<<" "<<c.visits<<" "<<c.leaves<<" "<<c.unresolved<<" "<<c.bad<<endl;}
    }
    ofstream summary("world/registered-metric-cover-counts.txt");
    for(int j=0;j<nslab;j++)summary<<j<<" "<<setprecision(17)<<cuts[j]<<" "<<cuts[j+1]<<" "
                                 <<total[j].visits<<" "<<total[j].leaves<<" "<<total[j].unresolved<<" "<<total[j].bad<<"\n";
}
