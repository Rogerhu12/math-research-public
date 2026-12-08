// Exact integer screening of both globally oriented critical feet on an entire closed surface.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>

using i64=std::int64_t;
using i128=__int128_t;
using Bounds=std::array<i64,2>;
using Box=std::array<Bounds,3>;
struct Station { Box x,n; i64 ell; };
struct Node { Station s; int a,b,left=-1,right=-1; };
std::vector<Station> points;
std::vector<Node> tree;
std::vector<int> order;
std::ofstream unresolved;
i64 Q,S,visited=0,safe_sep=0,safe_normal=0,safe_tangent=0,unresolved_count=0;
i64 best_lower;
constexpr i64 B=2;

i64 positive_distance(const Bounds& b) {
    return std::max<i64>(0,std::max(b[0],-b[1]));
}
Bounds diff(Bounds a,Bounds b) { return {a[0]-b[1],a[1]-b[0]}; }
Bounds sum(Bounds a,Bounds b) { return {a[0]+b[0],a[1]+b[1]}; }
Box difference(const Box& a,const Box& b) {
    Box q;
    for(int k=0;k<3;k++)q[k]=diff(a[k],b[k]);
    return q;
}
i128 square(i64 x){return static_cast<i128>(x)*x;}
i128 norm_lower(const Box& v) {
    i128 ret=0;
    for(auto b:v)ret+=square(positive_distance(b));
    return ret;
}
std::array<i128,2> product(Bounds a,Bounds b) {
    std::array<i128,4> t;
    for(int i=0;i<2;i++)for(int j=0;j<2;j++)t[2*i+j]=static_cast<i128>(a[i])*b[j];
    return {*std::min_element(t.begin(),t.end()),*std::max_element(t.begin(),t.end())};
}
bool tangent_excluded(const Box& d,const Box& n,i64 ep,i64 eq){
    // |(b-a) cross N_a| <= ell_p+ell_q+s B ell_p, s <= S/Q.
    i128 lim=static_cast<i128>(ep+eq)*Q+static_cast<i128>(S)*B*ep;
    i128 total=0;
    for(int k=0;k<3;k++) {
        int i=(k+1)%3,j=(k+2)%3;
        auto a=product(d[i],n[j]),b=product(d[j],n[i]);
        i128 lo=a[0]-b[1],hi=a[1]-b[0],v=std::max<i128>(0,std::max(lo,-hi));
        if(v>lim)return true;
        total+=v*v;
    }
    return total>lim*lim;
}
unsigned reason(const Station& a,const Station& b){
    // Nearest-ball contact in the connected complement gives antiparallel normals.
    i64 e=a.ell+b.ell;Box normals;
    for(int k=0;k<3;k++)normals[k]=sum(a.n[k],b.n[k]);
    if(norm_lower(normals)>square(B*e))return 2;
    Box d=difference(b.x,a.x);
    i128 ell2=square(a.ell)+square(b.ell);
    if((norm_lower(d)-square(S)-square(e))*Q>static_cast<i128>(S)*B*ell2)return 1;
    if(tangent_excluded(d,a.n,a.ell,b.ell)||tangent_excluded(d,b.n,b.ell,a.ell))return 3;
    return 0;
}
void count_reason(unsigned reason){
    if(reason==1)safe_sep++;
    else if(reason==2)safe_normal++;
    else if(reason==3)safe_tangent++;
}
i64 integer_root(i128 n){
    if(n<=0)return 0;
    i64 a=0,b=1;
    while(square(b)<=n)b*=2;
    while(b-a>1){
        i64 m=a+(b-a)/2;
        if(square(m)<=n)a=m;else b=m;
    }
    return a;
}
void save_pair(int ia,int ib){
    const auto&a=points[ia];const auto&b=points[ib];
    auto d=difference(a.x,b.x);
    i128 shifts=B*(square(a.ell)+square(b.ell));
    i64 minus=static_cast<i64>((shifts+2*Q-1)/(2*Q));
    i64 lo=std::max<i64>(0,integer_root(norm_lower(d)-square(a.ell+b.ell))-minus);
    best_lower=std::min(best_lower,lo);
    std::int32_t keys[2]={ia,ib};
    unresolved.write(reinterpret_cast<char*>(keys),sizeof keys);unresolved_count++;
}
Station unite(Station a,const Station& b){
    for(int i=0;i<3;i++){
        a.x[i]={std::min(a.x[i][0],b.x[i][0]),std::max(a.x[i][1],b.x[i][1])};
        a.n[i]={std::min(a.n[i][0],b.n[i][0]),std::max(a.n[i][1],b.n[i][1])};
    }
    a.ell=std::max(a.ell,b.ell);return a;
}
int build(int a,int b) {
    Station v=points[order[a]];
    for(int j=a+1;j<b;j++)v=unite(v,points[order[j]]);
    int k=tree.size();tree.push_back({v,a,b});
    if(b-a<=12)return k;
    int axis=0;i64 maxspan=-1;
    for(int i=0;i<6;i++){
        Bounds q=i<3?v.x[i]:v.n[i-3];
        i64 span=(q[1]-q[0])*(i<3?1:2);
        if(span>maxspan){axis=i;maxspan=span;}
    }
    int m=(a+b)/2;
    auto center=[&](int id){auto z=axis<3?points[id].x[axis]:points[id].n[axis-3];return z[0]+z[1];};
    std::nth_element(order.begin()+a,order.begin()+m,order.begin()+b,[&](int i,int j){return center(i)<center(j);});
    int left=build(a,m),right=build(m,b);tree[k].left=left;tree[k].right=right;
    return k;
}
void scan(int a,int b){
    const auto&x=tree[a];const auto&y=tree[b];visited++;
    unsigned match=reason(x.s,y.s);
    if(match){count_reason(match);return;}
    if(x.left<0&&y.left<0){
        for(int i=x.a;i<x.b;i++)for(int j=y.a;j<y.b;j++)if(a!=b||j<=i){
            int ia=order[i],ib=order[j];unsigned tag=reason(points[ia],points[ib]);
            if(tag)count_reason(tag);else save_pair(ia,ib);
        }
    }else if(a==b){
        scan(x.left,x.left);scan(x.left,x.right);scan(x.right,x.right);
    }else if(y.left<0||(x.left>=0&&x.b-x.a>=y.b-y.a)){
        scan(x.left,b);scan(x.right,b);
    }else{
        scan(a,y.left);scan(a,y.right);
    }
}
int main(){
    std::ifstream file("actual-position-normal-net.bin",std::ios::binary),params("true-net-format.txt");
    i64 n,e;params>>n>>Q>>S>>e;
    if(!file||!params||Q!=100000000||n<1||n>6000000||S<=0||S>3*Q||e<=0||e>2400000)return 1;
    Station a{},b{};
    a.n[0]={Q,Q};b.n[0]={-Q,-Q};a.ell=b.ell=e;
    a.x[0]={0,0};b.x[0]={S-4*e,S-4*e};
    if(reason(a,b)!=0||reason(a,a)!=2)return 6;
    b.x[0]={S+5*e,S+5*e};if(reason(a,b)!=1)return 7;
    b.x[0]={0,0};b.x[1]={S-4*e,S-4*e};if(reason(a,b)!=3)return 8;
    std::array<i64,17> rec{};
    for(i64 j=0;j<n;j++){
        file.read(reinterpret_cast<char*>(rec.data()),sizeof rec);
        Station p{};p.ell=e;
        if(!file)return 2;
        for(int i=0;i<3;i++){
            p.x[i]={rec[5+2*i],rec[6+2*i]};p.n[i]={rec[11+2*i],rec[12+2*i]};
            if(p.x[i][0]>p.x[i][1]||p.n[i][0]>p.n[i][1]||p.x[i][0]<-500*Q||p.x[i][1]>500*Q||
               p.n[i][0]<-2*Q||p.n[i][1]>2*Q)return 3;
        }
        points.push_back(p);
    }
    if(file.peek()!=std::ifstream::traits_type::eof())return 4;
    order.resize(n);std::iota(order.begin(),order.end(),0);tree.reserve(n/4+4);build(0,n);
    best_lower=S;unresolved.open("retained-opposite-critical-foot-pairs.bin",std::ios::binary);
    scan(0,0);unresolved.close();if(!unresolved)return 5;
    std::ofstream out("directed-double-normal-intersection-counts.txt");
    out<<visited<<" "<<safe_sep<<" "<<safe_normal<<" "<<safe_tangent<<" "<<unresolved_count<<" "<<best_lower<<"\n";
}
