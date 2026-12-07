// The floating oracle chooses weights and locations. All coverage and geometric certificates use integers.
#define main native_oracle_main
#include "oracle.cpp"
#undef main
#include <map>
#include <queue>
#include <tuple>
#include <cstdint>

using I=std::int64_t;
using W=__int128_t;
using P=std::array<I,3>;
constexpr I DEN=419430400LL;
constexpr I GAS=1000000;
constexpr I ETA=1301; // greater than .0000021*DEN and less than .0000032*DEN
constexpr I FIBRE=420; // ceiling(1e-6*DEN)
constexpr I WIDTH=820; // raw bracket radius less than 2e-6
constexpr I FILL=21390950; // at most .051001 in world units
constexpr I RHO=435*DEN/1000;
constexpr I BIN=DEN/20;
W norm2(const P&a,const P&b){W s=0;for(int k=0;k<3;k++){W d=W(a[k])-b[k];s+=d*d;}return s;}
I cv(W a,W b){return I((a+b-1)/b);}
I ceil_sqrt(W z){
    if(z<0)throw std::runtime_error("negative square");
    I a=I(std::sqrt((long double)z));while(W(a)*a<z)++a;while(a&&W(a-1)*(a-1)>=z)--a;return a;
}
I flsqrt(W z){I a=ceil_sqrt(z);return W(a)*a==z?a:a-1;}
Vec vreal(const P&x){return Vec(double(x[0])/DEN,double(x[1])/DEN,double(x[2])/DEN);}
P integer(const Vec&v){return {std::llround(v[0]*DEN),std::llround(v[1]*DEN),std::llround(v[2]*DEN)};}

struct IKD {
    const std::vector<P>&a;std::vector<int> ids;
    explicit IKD(const std::vector<P>&src):a(src),ids(src.size()){
        std::iota(ids.begin(),ids.end(),0);build(0,int(ids.size()),0);
    }
    void build(int l,int r,int k){
        if(l>=r)return;
        int h=(l+r)/2;
        std::nth_element(ids.begin()+l,ids.begin()+h,ids.begin()+r,[&](int i,int j){return a[i][k]<a[j][k];});
        build(l,h,(k+1)%3);build(h+1,r,(k+1)%3);
    }
    void visit(const P&q,int l,int r,int k,W&best)const{
        if(l>=r)return;
        int h=(l+r)/2,j=ids[h];best=std::min(best,norm2(a[j],q));I d=q[k]-a[j][k];
        int n=(k+1)%3;
        if(d<0){visit(q,l,h,n,best);if(W(d)*d<best)visit(q,h+1,r,n,best);}
        else{visit(q,h+1,r,n,best);if(W(d)*d<best)visit(q,l,h,n,best);}
    }
    W dist(const P&q)const{W best=norm2(a[0],q);visit(q,0,int(ids.size()),0,best);return best;}
};
struct ActualRaw{
    std::vector<P>a;std::vector<Vec>p;IKD ik;Nearest tree;
    static std::vector<Vec> floating(const std::vector<P>&a){std::vector<Vec> p;for(auto&x:a)p.push_back(vreal(x));return p;}
    explicit ActualRaw(std::vector<P> ai):a(std::move(ai)),p(floating(a)),ik(a),tree(p){}
    Candidate propose(const Vec&x)const{
        std::vector<int>S={tree.query(x).first};Candidate q;
        for(int it=0;it<64;it++){
            q=correct(x,p,S);if(!std::isfinite(q.H))throw std::runtime_error("empty proposal");
            Vec y=2*x-q.m;auto v=tree.query(y);
            if(.5*(q.var+(y-q.m).squaredNorm()-v.second)<2e-13*std::max(1.,q.H))break;
            S.clear();for(int j=0;j<q.size;j++)if(q.wt[j]>1e-15)S.push_back(q.id[j]);
            if(std::find(S.begin(),S.end(),v.first)!=S.end())break;
            S.push_back(v.first);
        }
        return q;
    }
    int sign(const P&x,I halfdiag)const{
        auto q=propose(vreal(x));I wd[4]{},sum=0;
        W mm[3]{};W vm=0;P zero{0,0,0};
        for(int j=0;j<q.size;j++){wd[j]=std::max(0LL,std::llround(q.wt[j]*1000000.));sum+=wd[j];
            vm+=W(wd[j])*norm2(a[q.id[j]],zero);for(int k=0;k<3;k++)mm[k]+=W(wd[j])*a[q.id[j]][k];}
        if(!sum)throw std::runtime_error("invalid probability proposal");
        W sum2=W(sum)*sum,up=-W(DEN)*DEN*sum2+2*sum*vm;
        for(int k=0;k<3;k++){W d=W(sum)*x[k]-mm[k];up+=4*d*d-2*mm[k]*mm[k];}
        I dnear=halfdiag?ceil_sqrt(ik.dist(x)):0;
        W err=2*W(dnear)*halfdiag+W(halfdiag)*halfdiag;
        if(up < -4*err*sum2)return -1;
        P m0=integer(q.m),y;
        for(int k=0;k<3;k++)y[k]=2*x[k]-m0[k];
        W low=2*ik.dist(y)-4*norm2(x,m0)-W(DEN)*DEN;
        if(low>4*err)return 1;
        return 0;
    }
    bool bracket(const P&x)const{
        Vec xx=vreal(x);auto q=propose(xx);Vec g=xx-q.m;
        if(g.norm()<.25)return false;
        g.normalize();P u=x,v=x;
        for(int k=0;k<3;k++){I t=std::llround(g[k]*(WIDTH-2));u[k]-=t;v[k]+=t;}
        if(norm2(u,x)>W(WIDTH)*WIDTH)return false;
        return sign(u,0)<0&&sign(v,0)>0;
    }
    P project(const P&x)const{
        Vec v=vreal(x);
        for(int it=0;it<9;it++){auto q=propose(v);Vec g=2*(v-q.m);
            if(g.squaredNorm()<.1)break;v-=(q.H-.25)*g/g.squaredNorm();}
        return integer(v);
    }
};
struct Cover{
    const ActualRaw& raw;std::vector<P> points;std::map<P,std::vector<int>> bins;
    I charged=0,positive=0,negative=0,unresolved=0,newp=0,oldfail=0,depth=0;
    explicit Cover(const ActualRaw&r):raw(r){}
    static I bin(I x){return x>=0?x/BIN:-((-x+BIN-1)/BIN);}
    static P key(const P&x){return {bin(x[0]),bin(x[1]),bin(x[2])};}
    void add(const P&x){int j=int(points.size());points.push_back(x);bins[key(x)].push_back(j);}
    bool covers(const P&x,I halfdiag)const{
        I d=FILL-ETA-FIBRE-halfdiag;if(d<0)return false;
        for(I i=bin(x[0]-d);i<=bin(x[0]+d);i++)for(I j=bin(x[1]-d);j<=bin(x[1]+d);j++)
        for(I k=bin(x[2]-d);k<=bin(x[2]+d);k++){auto it=bins.find(P{i,j,k});if(it==bins.end())continue;
            for(int n:it->second)if(norm2(x,points[n])<=W(d)*d)return true;}
        return false;
    }
    void cell(P x,I h,I lev){
        depth=std::max(depth,lev);I hd=ceil_sqrt(3*W(h)*h);
        if(covers(x,hd)){charged++;return;}
        int v=raw.sign(x,hd);
        if(v>0){positive++;return;}if(v<0){negative++;return;}
        if(hd<FILL/2){
            P y=raw.project(x);
            if(norm2(x,y)<=W(FILL-ETA-FIBRE-hd)*(FILL-ETA-FIBRE-hd)&&raw.bracket(y)){
                add(y);newp++;charged++;return;
            }
        }
        if(h<=32){unresolved++;return;}
        I k=h/2;
        for(I i:{-k,k})for(I j:{-k,k})for(I t:{-k,k})cell(P{x[0]+i,x[1]+j,x[2]+t},k,lev+1);
    }
};
I edge_length(I d){
    if(5*W(d)>4*W(RHO))throw std::runtime_error("arcsin argument exceeds .4");
    // (1-.4^2)^(-3/2) < 1.31. Integrate (1-t^2)^(-1/2) <= 1+t^2*1.31/2.
    I length=d+cv(131*W(d)*d*d,2400*W(RHO)*RHO);
    return cv(W(length)*GAS,DEN);
}
int main(){
    std::ifstream in("input.bin",std::ios::binary);
    auto read=[&](char*p,size_t n){in.read(p,n);if(!in)throw std::runtime_error("incomplete input");};
    I n,k;read((char*)&n,8);read((char*)&k,8);if(n!=34355||k<7000||k>15000)throw std::runtime_error("sizes");
    std::vector<P>A(n),labels(k);read((char*)A.data(),24*n);read((char*)labels.data(),24*k);
    for(auto&a:A)for(I x:a)if(std::abs(x)>3*DEN)throw std::runtime_error("source bound");
    I half=I(1)<<31;if(half<3*DEN+DEN/2+FIBRE)throw std::runtime_error("root does not enclose the raw body");
    ActualRaw raw(A);Cover cov(raw);
    for(auto&x:labels){if(raw.bracket(x))cov.add(x);else cov.oldfail++;}
    cov.cell({0,0,0},half,0);
    if(cov.unresolved||cov.points.size()>45000)throw std::runtime_error("uncovered sphere or unexpectedly large input");
    std::ofstream cert("result/directed-world-surface-cover-and-all-label-graph.txt");
    cert<<"cover "<<cov.points.size()<<" inserted "<<cov.newp<<" original_bracket_fail "<<cov.oldfail
        <<" charged "<<cov.charged<<" positive "<<cov.positive<<" negative "<<cov.negative<<" depth "<<cov.depth<<'\n';
    const auto&pts=cov.points;int m=int(pts.size());
    std::ofstream ptsfile("result/complete-directed-registered-stations.bin",std::ios::binary);
    ptsfile.write((const char*)pts.data(),24*m);
    std::vector<std::vector<std::pair<int,int>>> edges(m);I nedge=0;
    for(int i=0;i<m;i++)for(int j=0;j<i;j++){
        W sq=norm2(pts[i],pts[j]);if(sq>W(34*DEN/100)*(34*DEN/100))continue;
        int u=int(edge_length(ceil_sqrt(sq)+2*ETA));edges[i].push_back({j,u});edges[j].push_back({i,u});nedge++;
    }
    // Distances on the graph are integer microns. Only a supplied upper path is needed.
    I Usmall=edge_length(FILL),amp=2606895; // amp < .6*4.34482576334 in microns
    I endcap=1738462; // upper bound .4*4.346153 in microns, covering the diameter normalization
    std::array<int,10> distors={0,2,5,10,15,20,30,40,60,80}; // per thousand
    std::vector<I> mx(distors.size(),0),px(mx),qx(mx),md(mx),cd(mx);
    std::vector<int> ds(m);
    using E=std::pair<int,int>;
    for(int i=0;i<m;i++){
        std::fill(ds.begin(),ds.end(),2000000000);ds[i]=0;
        std::priority_queue<E,std::vector<E>,std::greater<E>> q;q.push({0,i});
        while(!q.empty()){auto [v,j]=q.top();q.pop();if(ds[j]!=v)continue;
            for(auto [to,w]:edges[j])if(v+w<ds[to]){ds[to]=v+w;q.push({v+w,to});}}
        if(*std::max_element(ds.begin(),ds.end())>=2000000000)throw std::runtime_error("disconnected upper graph");
        for(int j=i;j<m;j++){
            I lower=std::max<I>(0,flsqrt(norm2(pts[i],pts[j]))-2*(FILL+ETA));
            lower=I(W(lower)*GAS/DEN);
            I upper=ds[j]+2*Usmall;
            for(size_t z=0;z<distors.size();z++){
                I lam=distors[z];
                I chord=lower*(1000-lam)/1000;
                if(chord>endcap)continue;
                I arc=cv(W(1000002)*(1000+lam)*upper,1000000*1000LL);
                if(arc-chord>mx[z]){mx[z]=arc-chord;px[z]=i;qx[z]=j;md[z]=arc;cd[z]=chord;}
            }
        }
    }
    cert<<"edges "<<nedge<<" radius_integer "<<FILL<<" scale "<<DEN<<" source_attachment_um "<<Usmall<<'\n';
    for(size_t a=0;a<distors.size();a++)cert<<"LIP "<<distors[a]<<" PERMILLE all_pair_upper_um "<<mx[a]
       <<" goal_lower_um "<<amp<<" max_stations "<<px[a]<<" "<<qx[a]<<" path_um "<<md[a]<<" chord_lower_um "<<cd[a]<<'\n';
    cert.close();std::ifstream pp("result/directed-world-surface-cover-and-all-label-graph.txt");std::cout<<pp.rdbuf();
    return 0;
}
