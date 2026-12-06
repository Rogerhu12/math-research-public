#include <algorithm>
#include <array>
#include <cmath>
#include <cstddef>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <vector>

namespace {
using Vec = std::array<double,3>;
double dot(const Vec &a,const Vec &b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
Vec difference(const Vec &a,const Vec &b){return {a[0]-b[0],a[1]-b[1],a[2]-b[2]};}
Vec cross(const Vec &a,const Vec &b){return {a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};}
Vec unit(Vec a){double n=std::sqrt(dot(a,a));if(!(n>0))throw std::invalid_argument("zero direction");for(double &v:a)v/=n;return a;}

struct Box{
    std::array<Vec,3> directions;
    Vec lo,hi;
    int left=-1,right=-1,begin=0,end=0;
    double gram_bound=1.;
};
struct Witness{
    double value=-std::numeric_limits<double>::infinity();
    int source=-1,target=-1;
    void update(double v,int i,int j){if(v>value){value=v;source=i;target=j;}}
};

class Search{
public:
    std::vector<Vec> pts,normals;
    std::vector<int> ids;
    std::vector<Box> boxes;
    std::array<Witness,2> ratio,gap;
    std::array<long long,4> counts{};
    double radius,cut2,roundoff;
    Search(int n,const double *x,const double *normal,double r,double min_chord):
        pts(n),normals(n),ids(n),radius(r),cut2(min_chord*min_chord){
        if(n<2 || !(radius>0) || !(cut2>0))throw std::invalid_argument("invalid finite cloud");
        double mag=1.;
        for(int i=0;i<n;++i){
            for(int k=0;k<3;++k){
                pts[i][k]=x[3*i+k];normals[i][k]=normal[3*i+k];
                if(!std::isfinite(pts[i][k]) || !std::isfinite(normals[i][k]))throw std::invalid_argument("non-finite input");
                mag=std::max(mag,std::abs(pts[i][k]));
            }
            normals[i]=unit(normals[i]);
        }
        roundoff=128*std::numeric_limits<double>::epsilon()*(1.+mag+radius);
        std::iota(ids.begin(),ids.end(),0);
        boxes.reserve(n/6+3);
        build(0,n);
    }

    int build(int begin,int end){
        int id=static_cast<int>(boxes.size());boxes.emplace_back();
        Box box;box.begin=begin;box.end=end;
        Vec n{};for(int k=begin;k<end;++k)for(int d=0;d<3;++d)n[d]+=normals[ids[k]][d];
        if(dot(n,n)<.01*(end-begin)*(end-begin))n={0.,0.,1.};
        n=unit(n);
        int q=0;for(int k=1;k<3;++k)if(std::abs(n[k])<std::abs(n[q]))q=k;
        Vec e{};e[q]=1.;
        box.directions[0]=unit(cross(n,e));box.directions[1]=unit(cross(n,box.directions[0]));box.directions[2]=n;
        box.gram_bound=0.;
        for(int k=0;k<3;++k){
            const Vec &v=box.directions[k];
            double row=0.;for(int j=0;j<3;++j)row+=std::abs(dot(v,box.directions[j]));
            box.gram_bound=std::max(box.gram_bound,row);
            double low=std::numeric_limits<double>::infinity(),high=-low;
            for(int j=begin;j<end;++j){double d=dot(v,pts[ids[j]]);low=std::min(low,d);high=std::max(high,d);}
            box.lo[k]=low-roundoff;box.hi[k]=high+roundoff;
        }
        box.gram_bound+=64*std::numeric_limits<double>::epsilon();
        if(end-begin>20){
            int axis=0;for(int j=1;j<3;++j)if(box.hi[j]-box.lo[j]>box.hi[axis]-box.lo[axis])axis=j;
            int mid=begin+(end-begin)/2;
            const Vec v=box.directions[axis];
            std::nth_element(ids.begin()+begin,ids.begin()+mid,ids.begin()+end,[&](int a,int b){return dot(v,pts[a])<dot(v,pts[b]);});
            box.left=build(begin,mid);box.right=build(mid,end);
        }
        boxes[id]=box;return id;
    }

    void pair(int i,int j){
        if(i==j)return;
        const Vec d=difference(pts[j],pts[i]);double sq=dot(d,d);
        if(sq<cut2)return;
        ++counts[2];
        double twice=2.*dot(normals[i],d);
        for(int side=0;side<2;++side){
            const double h=side?twice:-twice;
            ratio[side].update(h/sq,i,j);gap[side].update(radius*h-sq,i,j);
        }
    }

    bool can_contain(const Box &box,const Vec &P,const Vec &N,double t,double threshold) const{
        double d2=0.;
        // All target projections are enclosed. Gershgorin bounds the squared
        // operator norm of the three stored floating direction rows.
        for(int d=0;d<3;++d){
            const double c=P[d]+t*N[d];
            const double pad=roundoff*(1.+std::abs(t));
            double distance=std::max({0.,box.lo[d]-c-pad,c-box.hi[d]-pad});
            d2+=distance*distance;
        }
        const double slack=roundoff*(1.+t*t+std::abs(threshold));
        return d2<=box.gram_bound*(threshold+slack);
    }

    void visit(int i,int id){
        const Box &b=boxes[id];Vec p,n;
        for(int z=0;z<3;++z){p[z]=dot(pts[i],b.directions[z]);n[z]=dot(normals[i],b.directions[z]);}
        ++counts[0];
        bool keep=false;
        for(int side=0;side<2 && !keep;++side){
            const int sign=side?1:-1;
            const double k=ratio[side].value;
            if(!(k>1.e-11)){keep=true;break;}
            // Float-normal norm may differ slightly from one. Both ball
            // distances below use its actual squared norm in their thresholds.
            const double nsq=dot(normals[i],normals[i]);
            const double t=1./k;
            keep=can_contain(b,p,n,sign*t,t*t*nsq) ||
                can_contain(b,p,n,sign*radius,radius*radius*nsq-gap[side].value);
        }
        if(!keep){++counts[1];return;}
        if(b.left<0){for(int j=b.begin;j<b.end;++j)pair(i,ids[j]);return;}
        visit(i,b.left);visit(i,b.right);
    }

    void solve(const int *seed,int nseed){
        const int n=static_cast<int>(pts.size());
        for(int s=0;s<nseed;++s){
            const int i=seed[2*s],j=seed[2*s+1];
            if(i<0 || j<0 || i>=n || j>=n)throw std::invalid_argument("invalid seed");
            pair(i,j);
        }
        // Neighbors in the tree permutation give inexpensive eligible starting
        // witnesses. All candidates are subsequently checked or excluded.
        for(int i=0;i<n;++i){
            for(int d=1;d<=12 && i+d<n;++d){pair(ids[i],ids[i+d]);pair(ids[i+d],ids[i]);}
        }
        for(int i:ids)visit(i,0);
        for(int side=0;side<2;++side)if(ratio[side].source<0)throw std::invalid_argument("no eligible pairs");
        counts[3]=static_cast<long long>(boxes.size());
    }
};
}

extern "C" int spindle_all_rolling_pairs(int n,const double *p,const double *normal,double radius,
    double min_chord,const int *seed,int nseed,int *result,double *values,long long *counts){
    try{
        Search s(n,p,normal,radius,min_chord);s.solve(seed,nseed);
        for(int side=0;side<2;++side){
            const Witness w[2]={s.ratio[side],s.gap[side]};
            for(int k=0;k<2;++k){
                const int j=2*side+k;result[2*j]=w[k].source;result[2*j+1]=w[k].target;values[j]=w[k].value;
            }
        }
        std::copy(s.counts.begin(),s.counts.end(),counts);
        return 0;
    }catch(const std::exception &){return 1;}
}
