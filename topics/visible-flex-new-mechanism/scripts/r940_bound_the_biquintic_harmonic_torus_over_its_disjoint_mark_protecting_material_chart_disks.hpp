#include "static_log_factor.hpp"
using ChartGram=array<I,3>;
vector<int> chart_nodes;
I exact_disk_scale2;
vector<array<I,9>> positive_weights;
struct MovingDisk {double cx,cy,r;vector<array<I,4>> values;};
struct DiskCopy {int id,sx,sy;};
vector<MovingDisk> material_disks;
vector<vector<DiskCopy>> disk_index;
void read_chart_ellipsoids(){
    if(shears.size()!=4)throw 151;
    ifstream f("marked-disk-physical-controls.meta");
    int n,m;long long unit,num,den;
    if(!(f>>n>>m>>unit>>num>>den)||n!=19||m<3||m>42||unit!=(1LL<<28)||num<1||num>den||den>(1LL<<26)||(den&(den-1)))throw 152;
    exact_disk_scale2=sq(I(double(num))/I(double(den)));
    material_disks.resize(m);
    ifstream centers("marked-disk-centers-and-radii.f64",ios::binary);
    for(auto& d:material_disks){
        double v[3];centers.read(reinterpret_cast<char*>(v),sizeof(v));
        if(!centers||!(0<=v[0]&&v[0]<1&&0<=v[1]&&v[1]<1&&0<v[2]&&v[2]<.05))throw 153;
        d.cx=v[0];d.cy=v[1];d.r=v[2];d.values.resize(n);
    }
    if(centers.peek()!=ifstream::traits_type::eof())throw 154;
    positive_weights.resize(n);chart_nodes.resize(n);
    for(int j=0;j<n;j++){
        if(!(f>>chart_nodes[j])||(j&&chart_nodes[j]<=chart_nodes[j-1]))throw 155;
        for(auto& d:material_disks)for(auto& x:d.values[j]){
            long long z;if(!(f>>z)||2*abs(z)>=unit)throw 156;
            x=double(z)/double(unit);
        }
        for(auto& x:positive_weights[j]){
            long long z;if(!(f>>z)||z<0||z>=unit||((j==0||j==n-1)&&z!=0))throw 157;
            x=double(z)/double(unit);
        }
    }
    string more;if(f>>more||chart_nodes.front()!=0||chart_nodes.back()!=435)throw 158;
    disk_index.resize(physical.nx*physical.ny);
    for(int i=0;i<physical.nx;i++)for(int j=0;j<physical.ny;j++){
        I x=I(i,i+1)/I(physical.nx),y=I(j,j+1)/I(physical.ny);
        auto& index=disk_index[i*physical.ny+j];
        for(int z=0;z<m;z++)for(int sx=-1;sx<=1;sx++)for(int sy=-1;sy<=1;sy++){
            auto& d=material_disks[z];
            I dx=x-I(d.cx)-I(sx),dy=y-I(d.cy)-I(sy);
            if((sq(dx)+sq(dy)-sq(I(d.r))).l<=0)index.push_back({z,sx,sy});
        }
    }
    read_logfactor();
    if(shears.size()!=5||shears.back().dim!=1)throw 159;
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
I disk_entry(const MovingDisk& d,const Address&s,int col){
    I a=d.values[s.lo][col];
    if(s.lo==s.hi)return lerp(a,d.values[s.lo+1][col],s.w);
    for(int k=s.lo+1;k<=s.hi;k++)a=hull(a,d.values[k][col]);return a;
}
array<V3,3> local_chart(int i,int j,const Tile&t,const Address&s){
    I x=(I(i)+I(t.x0,t.x1))/I(physical.nx),y=(I(j)+I(t.y0,t.y1))/I(physical.ny);
    array<V3,3> ans{};bool any=false;
    for(auto id:disk_index[i*physical.ny+j]){
        const auto& d=material_disks[id.id];I rr=sq(I(d.r));
        I v[2]={x-I(d.cx)-I(id.sx),y-I(d.cy)-I(id.sy)};
        I rad=(sq(v[0])+sq(v[1]))/rr;
        if(rad.l>1.)continue;
        I q=I(1)-rad;I z(max(0.,min(1.,q.l)),max(0.,min(1.,q.h)));
        I z2=sq(z),z3=z2*z,z4=sq(z2);
        I m[2][2];for(int a=0;a<2;a++)for(int b=0;b<2;b++)m[a][b]=disk_entry(d,s,2*a+b);
        array<V3,3> val{};
        for(int b=0;b<2;b++){
            I mv=v[0]*m[0][b]+v[1]*m[1][b];
            val[0][b]=z4*mv;
            for(int a=0;a<2;a++)val[1+a][b]=z4*m[a][b]-I(8)*z3*v[a]*mv/rr;
        }
        if(rad.h<1.)return val;
        for(int k=0;k<3;k++)for(int b=0;b<2;b++)ans[k][b]=any?hull(ans[k][b],val[k][b]):val[k][b];
        any=true;
    }
    if(any)for(int k=0;k<3;k++)for(int b=0;b<2;b++)ans[k][b]=hull(ans[k][b],I(0));
    return ans;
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
    Address s=chart_time(t);auto F=local_chart(i,j,t,s);auto u=F[0];
    auto v=moving_at_chart(i,j,t,u);Tang T{};
    for(int row=0;row<2;row++){
        auto J=F[1+row];J[row]=J[row]+I(1);
        for(int k=0;k<3;k++)T[row][k]=J[0]*v[0][k]+J[1]*v[1][k];
    }
    array<Tang,2>ref;ChartGram g{};array<double,3> center{};I w[2]={I(1)-I(weight1),I(weight1)};
    for(int z=0;z<2;z++){ref[z]=two_jets(shears[z],i,j,t,false);auto G=gram(ref[z]);for(int k=0;k<3;k++)center[k]+=mid(w[z])*mid(G[k]);}
    if(center[0]<=0)return prior;
    double off=center[1]/center[0],b=center[2]-off*center[1];if(b<=0)return prior;
    double aa=1/sqrt(center[0]),bb=1/sqrt(b);
    for(int z=0;z<2;z++){auto G=gram(whiten(ref[z],aa,off,bb));for(int k=0;k<3;k++)g[k]=g[k]+w[z]*G[k];}
    auto M=image_gram(whiten(T,aa,off,bb),s);
    const I scale2=exact_disk_scale2;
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
