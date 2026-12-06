// Exact integer comparisons after including the stated two lattice units of coordinate uncertainty.
// Every finite pair is either covered by a box bound or tested at its two actual lattice sites.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>
using I=std::int64_t;using A=std::array<I,4>;
constexpr I U=1<<24;
I sq(I x){return x*x;}
I R=(201*U+199)/200;
I interp=(29*sq(U)+99999)/100000;
I tau=sq(U)/100000;
struct Node{A lo,hi;int left=-1,right=-1,first,last;};
struct Tree{
    std::vector<A> values;std::vector<Node> nodes;
    Tree(const char* path){
        std::ifstream f(path,std::ios::binary);std::array<double,4> v;
        while(f.read((char*)v.data(),sizeof(v))){
            A a;for(int k=0;k<4;++k){if(!std::isfinite(v[k])||std::abs(v[k])>12)throw std::runtime_error("unbounded input");a[k]=std::llround(v[k]*U);}values.push_back(a);
        }
        if(values.empty())throw std::runtime_error("empty input");make(0,values.size());
    }
    int make(int l,int r){
        Node n;n.first=l;n.last=r;n.lo=n.hi=values[l];
        for(int i=l+1;i<r;++i)for(int k=0;k<4;++k){n.lo[k]=std::min(n.lo[k],values[i][k]);n.hi[k]=std::max(n.hi[k],values[i][k]);}
        int id=nodes.size();nodes.push_back(n);
        if(r-l>20){int d=0;for(int k=1;k<3;++k)if(n.hi[k]-n.lo[k]>n.hi[d]-n.lo[d])d=k;
            int m=(l+r)/2;std::nth_element(values.begin()+l,values.begin()+m,values.begin()+r,[d](const A& a,const A& b){return a[d]<b[d];});
            int ll=make(l,m),rr=make(m,r);nodes[id].left=ll;nodes[id].right=rr;
        }return id;
    }
};
struct Check{
    const Tree& a;const Tree& b;int mode;long long calls=0,close=0,leaves=0,fail=0;I worst=0;
    I bound(const A& al,const A& ah,const A& bl,const A& bh)const{
        if(mode==2){I d=(9739*U)/1000-ah[3]-bh[3]-2;
            if(d<=0)return -sq(U);I gap=sq(d);for(int k=0;k<3;++k)gap-=sq(std::max(ah[k]-bl[k],bh[k]-al[k])+2);return gap;}
        I gap=0;for(int k=0;k<3;++k){I x=std::max<I>({0,al[k]-bh[k]-2,bl[k]-ah[k]-2});gap+=sq(x);}
        if(mode==0)return gap-2*sq(ah[3]+1)-2*sq(R)-interp;
        I diff=std::max(std::abs(ah[3]-R),std::abs(al[3]-R))+2;
        if(sq(diff)<=tau)return 0;
        return gap-2*sq(diff)+2*tau-interp;
    }
    void walk(int i,int j){
        const auto& x=a.nodes[i];const auto& y=b.nodes[j];++calls;
        if(bound(x.lo,x.hi,y.lo,y.hi)>=0){++close;return;}
        if(x.left<0&&y.left<0){for(int m=x.first;m<x.last;++m)for(int n=y.first;n<y.last;++n){
                ++leaves;I gap=bound(a.values[m],a.values[m],b.values[n],b.values[n]);
                if(gap<0){++fail;worst=std::min(worst,gap);}
            }return;}
        if(y.left<0||(x.left>=0&&x.last-x.first>=y.last-y.first)){walk(x.left,j);walk(x.right,j);}
        else{walk(i,y.left);walk(i,y.right);}
    }
};
int main(int argc,char** argv){
    if(argc!=5)throw std::runtime_error("mode fileA fileB report");
    int mode=std::stoi(argv[1]);Tree a(argv[2]),b(argv[3]);Check q{a,b,mode};q.walk(0,0);
    std::ofstream f(argv[4]);f<<"{\"mode\":"<<mode<<",\"first\":"<<a.values.size()<<",\"second\":"<<b.values.size()
        <<",\"calls\":"<<q.calls<<",\"closed_box_pairs\":"<<q.close<<",\"exact_leaf_pairs\":"<<q.leaves<<",\"violating_pairs\":"<<q.fail
        <<",\"worst_lattice_units_squared\":"<<q.worst<<"}";std::cerr<<"INTEGER_CAP_PAIR "<<argv[4]<<" "
        <<a.values.size()<<" by "<<b.values.size()<<" failures "<<q.fail<<" worst "<<(double)q.worst/sq(U)<<" nodes "<<q.calls<<"\n";
}
