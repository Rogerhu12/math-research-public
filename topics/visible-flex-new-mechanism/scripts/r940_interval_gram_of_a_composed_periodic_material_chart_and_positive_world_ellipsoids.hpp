#include "static_log_factor.hpp"
using ChartGram=array<I,3>;
vector<int> chart_nodes;
vector<array<I,9>> positive_weights;
void read_chart_ellipsoids(){
    if(shears.size()!=4)throw 131;
    ifstream f("true-positive-chart-and-ellipsoids.meta");
    int count,n,m;long long denominator;
    if(!(f>>count>>n>>m>>denominator)||count!=19||n!=7||m!=8||denominator!=(1LL<<28))throw 132;
    Grid chart{5,n,m,2,count,{}};
    chart.c.resize(size_t(n)*m*2*count);
    positive_weights.resize(count);chart_nodes.resize(count);
    for(int j=0;j<count;j++){
        if(!(f>>chart_nodes[j])||(j&&chart_nodes[j]<=chart_nodes[j-1]))throw 133;
        for(int k=0;k<n*m*2;k++){
            long long v;if(!(f>>v)||abs(v)>=denominator)throw 134;
            chart.c[j*n*m*2+k]=double(v)/double(denominator);
        }
        for(I& b:positive_weights[j]){
            long long v;if(!(f>>v)||v<0||v>=denominator)throw 135;
            b=double(v)/double(denominator);
        }
    }
    string more;if(f>>more||chart_nodes.front()!=0||chart_nodes.back()!=435)throw 136;
    shears.push_back(std::move(chart));read_logfactor();
    if(shears.size()!=6||shears[4].dim!=2||shears[4].nt!=19||shears.back().dim!=1)throw 137;
}
struct Address {int lo,hi;I w;};
Address chart_time(const Tile&t){
    double a=t.k0,b=t.k1;
    if(t.k1==t.k0+1){a=max(a,(I(t.k0)+I(t.a)).l);b=min(b,(I(t.k0)+I(t.b)).h);}
    int i=max(0,min(int(chart_nodes.size())-2,int(upper_bound(chart_nodes.begin(),chart_nodes.end(),a)-chart_nodes.begin())-1));
    if(b<=chart_nodes[i+1])return {i,i,clip01((I(a,b)-I(chart_nodes[i]))/I(chart_nodes[i+1]-chart_nodes[i]))};
    int j=int(lower_bound(chart_nodes.begin(),chart_nodes.end(),b)-chart_nodes.begin());
    if(j>=int(chart_nodes.size()))throw 138;
    return {i,j,I(0)};
}
I chart_weight(const Address&s,int a){
    I u=positive_weights[s.lo][a];
    if(s.hi==s.lo)return lerp(u,positive_weights[s.lo+1][a],s.w);
    for(int k=s.lo+1;k<=s.hi;k++)u=hull(u,positive_weights[k][a]);return u;
}
V3 positive_chart_value(int i,int j,const Tile&t,const Address&s,int dx,int dy){
    const auto&g=shears[4];I x=(I(i)+I(t.x0,t.x1))*I(g.nx)/I(physical.nx);
    I y=(I(j)+I(t.y0,t.y1))*I(g.ny)/I(physical.ny);V3 ans{};bool first=true;
    for(int a=int(floor(x.l));a<=int(floor(x.h));a++)for(int b=int(floor(y.l));b<=int(floor(y.h));b++){
        I u=x-I(a),v=y-I(b);double l=max(0.,u.l),h=min(1.,u.h),bl=max(0.,v.l),bh=min(1.,v.h);
        if(l>h||bl>bh)continue;
        V3 z=power_value(g,s.lo,s.hi,a,b,I(l,h),I(bl,bh),dx,dy);
        if(s.hi==s.lo&&s.w.h>0){
            auto nz=power_value(g,s.lo+1,s.lo+1,a,b,I(l,h),I(bl,bh),dx,dy);
            for(int k=0;k<2;k++)z[k]=lerp(z[k],nz[k],s.w);
        }
        for(int k=0;k<2;k++)ans[k]=first?z[k]:hull(ans[k],z[k]);first=false;
    }
    if(first)throw 139;return ans;
}
Tang moving_at_chart(int i,int j,const Tile&t,const V3&u){
    I x=I(i)+I(t.x0,t.x1)+I(physical.nx)*u[0],y=I(j)+I(t.y0,t.y1)+I(physical.ny)*u[1];
    Tang out{};bool first=true;
    for(int a=int(floor(x.l));a<=int(floor(x.h));a++)for(int b=int(floor(y.l));b<=int(floor(y.h));b++){
        I v=x-I(a),w=y-I(b);double l=max(0.,v.l),h=min(1.,v.h),sl=max(0.,w.l),sh=min(1.,w.h);
        if(l>h||sl>sh)continue;
        Tile z=t;z.x0=l;z.x1=h;z.y0=sl;z.y1=sh;
        Tang cur=two_jets(physical,wrap_index(a,physical.nx),wrap_index(b,physical.ny),z,true);
        for(int r=0;r<2;r++)for(int k=0;k<3;k++)out[r][k]=first?cur[r][k]:hull(out[r][k],cur[r][k]);first=false;
    }
    if(first)throw 140;return out;
}
ChartGram image_gram(const Tang&T,const Address&s){
    constexpr int axis[9][3]={{1,0,0},{0,1,0},{0,0,1},{1,1,0},{1,-1,0},{1,0,1},{1,0,-1},{0,1,1},{0,1,-1}};
    auto base=gram(T);auto out=base;
    for(int z=0;z<9;z++){
        I a=chart_weight(s,z);if(a.h==0)continue;
        I g[2]={I(0),I(0)};int norm=0;for(int k=0;k<3;k++){norm+=axis[z][k]*axis[z][k];for(int r=0;r<2;r++)g[r]=g[r]+I(axis[z][k])*T[r][k];}
        out[0]=out[0]+a*(base[0]+sq(g[0])/I(norm));out[1]=out[1]+a*(base[1]+g[0]*g[1]/I(norm));out[2]=out[2]+a*(base[2]+sq(g[1])/I(norm));
    }
    return out;
}
constexpr double requested[3]={.3203125,.3359375,.3515625};
int classify(int i,int j,const Tile&t,int floor,int prior,bool*adverse=nullptr){
    Address s=chart_time(t);auto u=positive_chart_value(i,j,t,s,0,0);
    auto v=moving_at_chart(i,j,t,u);Tang T{};
    for(int row=0;row<2;row++){
        auto J=positive_chart_value(i,j,t,s,row==0,row==1);J[row]=J[row]+I(1);
        for(int k=0;k<3;k++)T[row][k]=J[0]*v[0][k]+J[1]*v[1][k];
    }
    array<Tang,2>ref;ChartGram g{};array<double,3> center{};I w[2]={I(1)-I(weight1),I(weight1)};
    for(int z=0;z<2;z++){ref[z]=two_jets(shears[z],i,j,t,false);auto G=gram(ref[z]);for(int k=0;k<3;k++)center[k]+=mid(w[z])*mid(G[k]);}
    if(center[0]<=0)return prior;
    double off=center[1]/center[0],b=center[2]-off*center[1];if(b<=0)return prior;
    double aa=1/sqrt(center[0]),bb=1/sqrt(b);
    for(int z=0;z<2;z++){auto G=gram(whiten(ref[z],aa,off,bb));for(int k=0;k<3;k++)g[k]=g[k]+w[z]*G[k];}
    auto M=image_gram(whiten(T,aa,off,bb),s);
    const I scale2=sq(I(262137.0))/sq(I(262144.0));
    I c=I(factor)*exp_logjet(logjet(i,j,I(t.x0,t.x1),I(t.y0,t.y1),0,0));
    for(int n=floor;n<prior;n++){
        ChartGram L,U;
        for(int k=0;k<3;k++){
            L[k]=scale2*M[k]-(I(1)-I(requested[n]))*c*g[k];
            U[k]=(I(1)+I(requested[n]))*c*g[k]-scale2*M[k];
        }
        auto neg=[](const ChartGram&v){return v[0].h<0||v[2].h<0||(v[0]*v[2]-sq(v[1])).h<0;};
        if(adverse&&n==floor&&(neg(L)||neg(U)))*adverse=true;
        if(pd(L[0],L[1],L[2])&&pd(U[0],U[1],U[2]))return n;
    }
    return prior;
}
