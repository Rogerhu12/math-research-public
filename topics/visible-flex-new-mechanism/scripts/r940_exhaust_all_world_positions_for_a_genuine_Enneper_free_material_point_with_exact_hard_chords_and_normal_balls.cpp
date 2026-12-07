#include <array>
#include <algorithm>
#include <fstream>
#include <iostream>
#include <vector>
#include <stdexcept>
#include <cstdint>
#include <cmath>
#include <string>
using I=std::int64_t;using P=std::array<I,3>;
struct Box{P a,b;};struct Node{P a,b;int l=-1,r=-1,site=-1;};
I sq(I t){return t*t;}
I sqdist(P a,P b){return sq(a[0]-b[0])+sq(a[1]-b[1])+sq(a[2]-b[2]);}
struct Balls{
    std::vector<P> c;std::vector<int> order;std::vector<Node> tree;
    int build(int lo,int hi){
        int m=tree.size();tree.push_back({});Node n;n.a=n.b=c[order[lo]];
        for(int i=lo+1;i<hi;i++)for(int j=0;j<3;j++){n.a[j]=std::min(n.a[j],c[order[i]][j]);n.b[j]=std::max(n.b[j],c[order[i]][j]);}
        if(hi-lo==1)n.site=order[lo];else{
            int ax=0;for(int j=1;j<3;j++)if(n.b[j]-n.a[j]>n.b[ax]-n.a[ax])ax=j;
            int mid=(lo+hi)/2;std::nth_element(order.begin()+lo,order.begin()+mid,order.begin()+hi,[&](int i,int j){return c[i][ax]<c[j][ax];});
            n.l=build(lo,mid);n.r=build(mid,hi);
        }tree[m]=n;return m;
    }
    int contains(const Box& w,I r,int k=0)const{
        const auto& n=tree[k];I s=0;
        for(int j=0;j<3;j++){
            // Twice the least possible largest distance to this axis's two endpoints.
            I mid=w.a[j]+w.b[j],gap=std::max({I(0),2*n.a[j]-mid,mid-2*n.b[j]});
            s+=sq(w.b[j]-w.a[j]+gap);
        }
        if(s>=4*sq(r))return -1;
        if(n.site>=0)return n.site;
        int z=contains(w,r,n.l);return z>=0?z:contains(w,r,n.r);
    }
};
struct Row{Box box;int code,index;};
struct Search{
    std::vector<P> C;std::vector<I> U,L;const Balls& normal;I R;
    I visited=0,limit=0;std::vector<Row> ledger;P witness{},seed{};
    int price(const Box& w,int& ix){
        for(int i=0;i<(int)C.size();i++){
            I a=0,b=0;for(int j=0;j<3;j++){a+=sq(std::max({I(0),C[i][j]-w.b[j],w.a[j]-C[i][j]}));b+=sq(std::max(std::abs(C[i][j]-w.a[j]),std::abs(C[i][j]-w.b[j])));}
            if(a>sq(U[i]+2)){ix=i;return 1;}
            if(b<sq(std::max(I(0),L[i]-2))){ix=i;return 2;}
        }ix=normal.contains(w,R-5);return ix>=0?3:0;
    }
    bool admissible(P p){
        for(int i=0;i<(int)C.size();i++){auto s=sqdist(p,C[i]);if(s>sq(std::max(I(0),U[i]-2)))return false;
            if(L[i]&&s<sq(L[i]+2))return false;}
        return normal.contains({p,p},R+6)<0;
    }
    // 0: all points excluded; 1: certified primal; 2: nonempty unresolved boxes.
    int rec(const Box& w){
        if(visited>=limit)return 2;++visited;int i=0,code=price(w,i);
        if(code){ledger.push_back({w,code,i});return 0;}
        P mid;int j=0;for(int k=0;k<3;k++){mid[k]=w.a[k]+(w.b[k]-w.a[k])/2;if(w.b[k]-w.a[k]>w.b[j]-w.a[j])j=k;}
        if(admissible(mid)){witness=mid;return 1;}
        if(w.b[j]-w.a[j]<2)return 2;
        Box left=w,right=w;left.b[j]=mid[j];right.a[j]=mid[j];
        if(seed[j]>mid[j])std::swap(left,right);
        int a=rec(left);if(a==1)return 1;int b=rec(right);return b==1?1:std::max(a,b);
    }
};
int main(){
    std::ifstream in("registered-outer-boxes.bin",std::ios::binary);
    std::ofstream out("out/three-dimensional-exact-positions-and-outcomes.txt"),trees("out/all-actually-empty-outer-box-leaves.txt");
    auto read=[&](auto &x){in.read(reinterpret_cast<char*>(&x),sizeof(x));if(!in)throw std::runtime_error("truncated input");};
    std::array<I,5> head;read(head);auto [K,N,R,count,lim]=head;std::vector<P> C(K);Balls bs;bs.c.resize(N);bs.order.resize(N);
    for(auto& p:C)read(p);for(int i=0;i<N;i++){read(bs.c[i]);bs.order[i]=i;}bs.build(0,N);
    for(int t=0;t<count;t++){
        I id;read(id);Search f{C,{},{},bs,R};f.U.resize(K);f.L.resize(K);for(auto& x:f.U)read(x);for(auto& x:f.L)read(x);read(f.seed);f.limit=lim;
        Box w;for(int j=0;j<3;j++){w.a[j]=-(I(1)<<29);w.b[j]=(I(1)<<29);for(int i=0;i<K;i++){w.a[j]=std::max(w.a[j],C[i][j]-f.U[i]-2);w.b[j]=std::min(w.b[j],C[i][j]+f.U[i]+2);}}
        int st=2;
        if(w.a[0]>w.b[0]||w.a[1]>w.b[1]||w.a[2]>w.b[2])st=0;
        else if(f.admissible(f.seed)){st=1;f.witness=f.seed;}else st=f.rec(w);
        out<<id<<" "<<st<<" "<<f.visited<<" "<<f.witness[0]<<" "<<f.witness[1]<<" "<<f.witness[2]<<"\n";
        if(!st){trees<<id<<" "<<f.ledger.size()<<"\n";for(auto row:f.ledger){for(auto k:row.box.a)trees<<k<<" ";for(auto k:row.box.b)trees<<k<<" ";trees<<row.code<<" "<<row.index<<"\n";}}
    }
}
