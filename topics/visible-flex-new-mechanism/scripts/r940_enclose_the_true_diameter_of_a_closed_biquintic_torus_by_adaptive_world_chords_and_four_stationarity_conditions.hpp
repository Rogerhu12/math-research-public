
#include <chrono>
#include <queue>
#include <deque>
#include <numeric>
#include <iomanip>
#include <algorithm>
#include <limits>

namespace capped {
struct Region {V box;int left=-1,right=-1,patch=-1,pop=1,depth=0;};
struct Pair {double bound;int a,b;bool operator<(const Pair& p) const {return bound<p.bound;}};
deque<P> patches;
deque<Region> regions;
vector<int> order;
vector<V> boxes;
priority_queue<Pair> todo;
double low2=0;
long long tested_pairs=0,stationary_exclusions=0;
V patch_box(const P& p){
    V b=p[0][0];for(const auto& row:p)for(V v:row)cover(b,v);return b;
}
int group(int lo,int hi){
    V v=boxes[order[lo]];for(int k=lo+1;k<hi;k++)cover(v,boxes[order[k]]);
    int id=regions.size();regions.push_back({v,-1,-1,-1,hi-lo,0});
    if(hi==lo+1){regions[id].patch=order[lo];return id;}
    int dir=0;for(int k=1;k<3;k++)if(v[k].h-v[k].l>v[dir].h-v[dir].l)dir=k;
    int m=(lo+hi)/2;
    nth_element(order.begin()+lo,order.begin()+m,order.begin()+hi,[&](int a,int b){return mid(boxes[a][dir])<mid(boxes[b][dir]);});
    regions[id].left=group(lo,m);regions[id].right=group(m,hi);return id;
}
void split(int id){
    auto& node=regions[id];if(node.left>=0)return;
    const P& p=patches[node.patch];double size[2]={0,0};
    for(int i=0;i<6;i++)for(int j=0;j<6;j++){
        if(i<5)size[0]=max(size[0],upper(p[i+1][j],p[i][j]));
        if(j<5)size[1]=max(size[1],upper(p[i][j+1],p[i][j]));
    }
    P a,b;divideP(p,a,b,size[1]>size[0]);int depth=node.depth+1;
    int pa=patches.size();patches.push_back(a);int pb=patches.size();patches.push_back(b);
    node.left=regions.size();regions.push_back({patch_box(a),-1,-1,pa,1,depth});
    node.right=regions.size();regions.push_back({patch_box(b),-1,-1,pb,1,depth});
}
double extent(V a){double w=0;for(I x:a)w=max(w,x.h-x.l);return w;}
bool possible_gradient(const P&p,V diff){
    for(int k=0;k<2;k++){
        bool first=true;I range=0;
        for(int i=0;i<6;i++)for(int j=0;j<6;j++){
            if((k==0&&i==5)||(k==1&&j==5))continue;
            V tangent=subv(k==0?p[i+1][j]:p[i][j+1],p[i][j]);
            I z=dot3(diff,tangent);
            range=first?z:hull(range,z);first=false;
        }
        if(range.h<0||range.l>0)return false;
    }
    return true;
}
void insert(int x,int y){
    const auto&a=regions[x];const auto&b=regions[y];tested_pairs++;
    V diff=subv(a.box,b.box);double bound=length_sq(diff).h;
    if(bound<=low2)return;
    if(a.patch>=0&&b.patch>=0){
        const P&A=patches[a.patch];const P&B=patches[b.patch];
        // This midpoint selects a real support direction; its precision never enters correctness.
        V h=midvec(diff);double ma=-numeric_limits<double>::infinity(),mb=numeric_limits<double>::infinity();
        for(const auto&r:A)for(V p:r)ma=max(ma,dot3(h,p).h);
        for(const auto&r:B)for(V p:r)mb=min(mb,dot3(h,p).l);
        I linear=I(2)*(I(ma)-I(mb))-dot3(h,h)+length_sq(subv(diff,h));
        bound=min(bound,linear.h);
        if(bound<=low2)return;
        if(!possible_gradient(A,diff)||!possible_gradient(B,diff)){stationary_exclusions++;return;}
        for(int i:{0,5})for(int j:{0,5})for(int s:{0,5})for(int t:{0,5})
            low2=max(low2,length_sq(subv(A[i][j],B[s][t])).l);
    }
    if(bound>low2)todo.push({bound,x,y});
}
int run(int argc,char**argv){
    if(argc!=4)return 41;
    double crude=stod(argv[1]),initial_low=stod(argv[2]),seconds=stod(argv[3]);
    if(!(0<initial_low&&initial_low<crude&&seconds>0))return 42;
    // The caller supplies a binary64 lower bound on a true chord, rounded down in Python.
    low2=sq(I(initial_low)).l;setup();is_chart=false;auto initial=loadphase(0);
    for(const P&p:initial){patches.push_back(p);boxes.push_back(patch_box(p));}
    order.resize(initial.size());iota(order.begin(),order.end(),0);
    int top=group(0,order.size());insert(top,top);
    auto start=chrono::steady_clock::now();long long pops=0;
    while(!todo.empty()){
        Pair p=todo.top();
        if(p.bound<=low2)break;
        if(p.bound-low2<2.e-11||patches.size()>450000||pops>=4500000)break;
        if((pops&1023)==0&&chrono::duration<double>(chrono::steady_clock::now()-start).count()>seconds)break;
        todo.pop();pops++;
        int i=p.a,j=p.b;auto&a=regions[i];auto&b=regions[j];
        if(i==j){split(i);insert(a.left,a.left);insert(a.left,a.right);insert(a.right,a.right);}
        else if((a.patch<0&&b.patch>=0)||(a.patch<0&&b.patch<0&&a.pop>=b.pop)||(a.patch>=0&&b.patch>=0&&extent(a.box)>=extent(b.box))){
            split(i);insert(a.left,j);insert(a.right,j);
        }else{split(j);insert(i,b.left);insert(i,b.right);}
    }
    // At every exit, all unprocessed potentially maximal pairs remain in the priority queue.
    double high2=todo.empty()?low2:max(low2,todo.top().bound);
    cout<<"diameter-square-interval "<<hexfloat<<low2<<" "<<high2<<defaultfloat<<" "<<pops<<" "<<patches.size()
        <<" "<<tested_pairs<<" "<<stationary_exclusions<<" "<<todo.size()<<endl;
    return 0;
}
}
int main(int argc,char**argv){return capped::run(argc,argv);}
