// A fully corrective active-set projection on the true weighted sites of a finite skin.
// The explicit primal objective and the power gap give a posteriori point and gradient prices.
#include <Eigen/Dense>
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <vector>
using V=Eigen::Vector3d;using M=Eigen::Matrix3d;
struct Site{V a;double w;};
struct Box{V lo,hi;double maxw;int left=-1,right=-1,l,r;};
struct Tree{
    std::vector<Site> sites;std::vector<int> idx;std::vector<Box> boxes;
    Tree(const char* path){
        std::ifstream f(path,std::ios::binary);std::array<double,4> p;
        while(f.read((char*)p.data(),sizeof(p)))sites.push_back({V(p[0],p[1],p[2]),p[3]});
        idx.resize(sites.size());std::iota(idx.begin(),idx.end(),0);
        if(sites.size()<4)throw std::runtime_error("missing sites");
        build(0,sites.size());
    }
    int build(int l,int r){
        auto p=sites[idx[l]];Box b{p.a,p.a,p.w,-1,-1,l,r};
        for(int j=l+1;j<r;++j){p=sites[idx[j]];b.lo=b.lo.cwiseMin(p.a);b.hi=b.hi.cwiseMax(p.a);b.maxw=std::max(b.maxw,p.w);}
        int id=boxes.size();boxes.push_back(b);
        if(r-l>16){Eigen::Index d;(b.hi-b.lo).maxCoeff(&d);int mid=(l+r)/2;
            std::nth_element(idx.begin()+l,idx.begin()+mid,idx.begin()+r,[&](int a,int b){return sites[a].a[d]<sites[b].a[d];});
            int a=build(l,mid),c=build(mid,r);boxes[id].left=a;boxes[id].right=c;
        }return id;
    }
    double lower(int id,const V& v)const{
        auto& b=boxes[id];V d=(b.lo-v).cwiseMax(v-b.hi).cwiseMax(0.);
        return d.squaredNorm()-2*b.maxw*b.maxw;
    }
    void nearest(int id,const V& v,int& candidate,double& power)const{
        const auto& b=boxes[id];if(lower(id,v)>power+2.e-13)return;
        if(b.left<0){for(int j=b.l;j<b.r;++j){const auto& s=sites[idx[j]];
            double p=(v-s.a).squaredNorm()-2*s.w*s.w;if(p<power){power=p;candidate=idx[j];}
        }}else{int i=b.left,k=b.right;if(lower(i,v)>lower(k,v))std::swap(i,k);
            nearest(i,v,candidate,power);nearest(k,v,candidate,power);}
    }
    int nearest(const V& v,double& value)const{int best=-1;value=1e100;nearest(0,v,best,value);return best;}
};
struct Face{std::array<int,4> a{};int n=0;std::array<double,4> w{};V c=V::Zero();double E=0,F=1e100,gap=1e100;M proj=M::Zero();};
Face optimize(const Tree& tr,const V& X,std::array<int,5> ids,int n){
    Face best;
    for(int mask=1;mask<(1<<n);++mask){
        int cnt=__builtin_popcount((unsigned)mask);if(cnt>4)continue;
        Face f;for(int i=0;i<n;++i)if(mask&(1<<i))f.a[f.n++]=ids[i];
        auto p=tr.sites[f.a[0]];f.c=p.a;f.w[0]=1.;f.E=-2*p.w*p.w;
        M D=M::Zero();V rhs=V::Zero();
        for(int j=1;j<cnt;++j){auto v=tr.sites[f.a[j]];V d=v.a-p.a;
            D.col(j-1)=d;rhs[j-1]=2*(X-p.a).dot(d)-.5*d.squaredNorm()+(v.w*v.w-p.w*p.w);}
        if(cnt>1){
            M G=D.transpose()*D;for(int j=cnt-1;j<3;++j)G(j,j)=1.;
            Eigen::FullPivLU<M> lu(G);lu.setThreshold(2e-15);
            if(lu.rank()!=3)continue;
            V u=lu.solve(rhs);f.w[0]=1.-u.sum();bool good=f.w[0]>=-4e-12;
            for(int j=1;j<cnt;++j){f.w[j]=u[j-1];good=good&&f.w[j]>=-4e-12;}if(!good)continue;
            // Clamp only roundoff negative barycentric coordinates; evaluate the attained primal value anew.
            double total=0;for(int j=0;j<cnt;++j){f.w[j]=std::max(0.,f.w[j]);total+=f.w[j];}
            f.c.setZero();for(int j=0;j<cnt;++j){f.w[j]/=total;f.c+=f.w[j]*tr.sites[f.a[j]].a;}
            f.E=0;for(int j=0;j<cnt;++j){auto q=tr.sites[f.a[j]];
                    f.E+=f.w[j]*((q.a-f.c).squaredNorm()-2*q.w*q.w);}
            f.proj=D*lu.solve(M(D.transpose()));
        }
        f.F=(X-f.c).squaredNorm()+.5*f.E;
        if(f.F<best.F-2e-16||(std::abs(f.F-best.F)<=2e-16&&f.n<best.n))best=f;
    }
    if(best.n==0)throw std::runtime_error("missing convex face");
    return best;
}
Face solve(const Tree& tr,const V& X,Face warm,int& its){
    std::array<int,5> ids{};int n=0;
    if(warm.n){for(int k=0;k<warm.n;++k)ids[n++]=warm.a[k];}
    else{double q;ids[n++]=tr.nearest(X,q);}
    for(int step=0;step<320;++step){
        ++its;auto f=optimize(tr,X,ids,n);V v=2*X-f.c;double value;int q=tr.nearest(v,value);
        f.gap=std::max(0.,.5*((v-f.c).squaredNorm()+f.E-value));
        if(f.gap<2e-12||std::find(f.a.begin(),f.a.begin()+f.n,q)!=f.a.begin()+f.n||step==319)return f;
        n=f.n;for(int j=0;j<n;++j)ids[j]=f.a[j];ids[n++]=q;
    }throw std::runtime_error("iteration");
}
int main(int argc,char** argv){
    if(argc!=4)throw std::runtime_error("sites xyz result");
    Tree tree(argv[1]);std::ifstream f(argv[2],std::ios::binary);std::ofstream out(argv[3],std::ios::binary);
    std::array<double,3> x;int count=0,loose=0,worstIter=0;double gap=0,res=0;
    while(f.read((char*)x.data(),sizeof(x))){
        V X(x.data());Face seed;int it=0;for(int k=0;k<7;++k){
            seed=solve(tree,X,seed,it);V v=X-seed.c;double F=seed.F-.5*seed.gap;
            if(std::abs(F)<1e-13||k==6)break;X-=(F/(2*v.squaredNorm()))*v;
        }
        double rho=(X-seed.c).norm();V N=(X-seed.c)/rho;
        M II=-(M::Identity()-2*seed.proj)/rho;
        std::array<double,24> rec{};for(int j=0;j<3;++j){rec[j]=X[j];rec[j+3]=N[j];rec[j+6]=seed.c[j];}
        rec[9]=rho;rec[10]=seed.gap;rec[11]=seed.F;rec[12]=seed.n;rec[13]=it;
        for(int j=0;j<3;++j)for(int k=0;k<3;++k)rec[14+3*j+k]=II(j,k);
        rec[23]=*std::min_element(seed.w.begin(),seed.w.begin()+seed.n);
        out.write((char*)rec.data(),sizeof(rec));gap=std::max(gap,seed.gap);res=std::max(res,std::abs(seed.F));
        loose+=seed.gap>2.e-10;worstIter=std::max(worstIter,it);++count;
    }
    std::cout<<"CORRECTED_ACTIVE_FOOT "<<count<<" maxgap "<<gap<<" maxF "<<res<<" loose "<<loose<<" maxiter "<<worstIter<<"\n";
}
