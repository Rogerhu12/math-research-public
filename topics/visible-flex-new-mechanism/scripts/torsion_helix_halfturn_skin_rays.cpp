// Floating, primal/dual-gap-checked ray initialization from actual finite weighted sites.
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <vector>
using P=std::array<double,3>;
P sub(P x,const P& y){for(int i=0;i<3;i++)x[i]-=y[i];return x;}
P shift(P x,double a,const P& d){for(int j=0;j<3;j++)x[j]+=a*d[j];return x;}
double dot(const P&a,const P&b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
struct Site{P c;double q,lift;};
struct Mix{std::vector<int> ids;std::vector<double> w;P y;double lift,obj;};
struct Eval{Mix m;double lower,upper;int iterations;};
struct Solver{
    std::vector<Site> sites;
    Mix evaluate(const std::vector<int>& id,const std::vector<double>& w,const P& x)const{
        P y{};double lift=0;for(size_t k=0;k<w.size();k++){const auto& p=sites[id[k]];y=shift(y,w[k],p.c);lift+=w[k]*p.lift;}
        return {id,w,y,lift,dot(x,x)+.5*dot(y,y)-2*dot(x,y)+.5*lift};
    }
    Mix refit(const std::vector<int>& pool,const P& x)const{
        Mix best;best.obj=std::numeric_limits<double>::infinity();int m=pool.size();
        for(int mask=1;mask<1<<m;mask++){
            int k=__builtin_popcount(unsigned(mask));if(k>4)continue;
            std::vector<int> id;for(int j=0;j<m;j++)if(mask>>j&1)id.push_back(pool[j]);
            const auto& p=sites[id[0]];P d[3]{};double a[3][4]{};
            for(int i=0;i<k-1;i++)d[i]=sub(sites[id[i+1]].c,p.c);
            for(int i=0;i<k-1;i++){
                for(int j=0;j<k-1;j++)a[i][j]=dot(d[i],d[j]);
                a[i][k-1]=2*dot(x,d[i])-dot(p.c,d[i])-.5*(sites[id[i+1]].lift-p.lift);
            }
            bool fail=false;
            for(int j=0;j<k-1;j++){
                int pi=j;for(int i=j+1;i<k-1;i++)if(std::abs(a[i][j])>std::abs(a[pi][j]))pi=i;
                if(std::abs(a[pi][j])<1.e-16){fail=true;break;}
                for(int h=j;h<k;h++)std::swap(a[pi][h],a[j][h]);
                double t=a[j][j];for(int h=j;h<k;h++)a[j][h]/=t;
                for(int i=0;i<k-1;i++)if(i!=j){t=a[i][j];for(int h=j;h<k;h++)a[i][h]-=t*a[j][h];}
            }
            if(fail)continue;
            std::vector<double> w(k,0.);w[0]=1.;for(int i=1;i<k;i++){w[i]=a[i-1][k-1];w[0]-=w[i];}
            if(*std::min_element(w.begin(),w.end())<-2e-11)continue;
            double sw=0;for(auto& z:w){z=std::max(0.,z);sw+=z;}for(auto& z:w)z/=sw;
            Mix t=evaluate(id,w,x);if(t.obj<best.obj)best=std::move(t);
        }
        if(!std::isfinite(best.obj))throw std::runtime_error("Empty finite convex correction");
        return best;
    }
    Eval solve(const P& x,const std::vector<int>& guess)const{
        auto m=refit(guess,x);double gap=1;
        for(int it=0;it<65;it++){
            P z=shift(m.y,-2.,x);int ix=-1;double mn=std::numeric_limits<double>::infinity();
            for(size_t i=0;i<sites.size();i++){double a=dot(z,sites[i].c)+.5*sites[i].lift;if(a<mn){mn=a;ix=int(i);}}
            gap=std::max(0.,dot(z,m.y)+.5*m.lift-mn);
            if(gap<8.e-12||std::find(m.ids.begin(),m.ids.end(),ix)!=m.ids.end())return {m,m.obj-gap,m.obj,it+1};
            auto pool=m.ids;pool.push_back(ix);m=refit(pool,x);
        }
        // Last corrected Mix needs its own fresh certificate.
        P z=shift(m.y,-2.,x);double mn=std::numeric_limits<double>::infinity();
        for(auto& p:sites)mn=std::min(mn,dot(z,p.c)+.5*p.lift);
        gap=std::max(0.,dot(z,m.y)+.5*m.lift-mn);
        return {m,m.obj-gap,m.obj,65};
    }
};
int main(int argc,char**argv){
    try{
        if(argc!=3)throw std::runtime_error("args input output");
        std::ifstream in(argv[1]);std::ofstream out(argv[2]);if(!in||!out)throw std::runtime_error("Missing files");
        int n,m;double step,reach;in>>n>>m>>step>>reach;if(n<=0||m<=0||step<=0||reach<=step)throw std::runtime_error("Invalid radial controls");
        Solver solver;
        for(int i=0;i<n;i++){Site p;for(auto& v:p.c)in>>v;in>>p.q;p.lift=dot(p.c,p.c)-2*p.q;solver.sites.push_back(p);}
        out<<std::setprecision(17);std::vector<int> guess{0};
        for(int ray=0;ray<m;ray++){
            P c,d;for(auto&v:c)in>>v;for(auto&v:d)in>>v;
            if(!in)throw std::runtime_error("Truncated ray list");
            double gap=0,at=0,right=0,before=0;int calls=0,maxit=0,ambiguity=0;
            auto sample=[&](double t){auto v=solver.solve(shift(c,t,d),guess);guess=v.m.ids;
                gap=std::max(gap,v.upper-v.lower);maxit=std::max(maxit,v.iterations);calls++;return v;};
            auto init=sample(0);if(init.upper>=0)throw std::runtime_error("Actual sampled generator ray starts outside");
            bool found=false;
            for(int k=1;k*step<=reach+step;k++){at=k*step;auto v=sample(at);
                if(v.lower>0){right=at;found=true;break;}
                if(v.upper<0)before=at;else ambiguity++;
            }
            if(!found)throw std::runtime_error("No sampled outward sign change");
            for(int it=0;it<35;it++){double t=(right+before)/2;auto v=sample(t);
                if(v.lower>0)right=t;else if(v.upper<0)before=t;
                else{ambiguity++;break;}if(right-before<3.e-10)break;
            }
            out<<before<<' '<<right<<' '<<gap<<' '<<calls<<' '<<maxit<<' '<<ambiguity<<'\n';
        }
        if(!out)throw std::runtime_error("Incomplete radial proposal output");
        return 0;
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 2;}
}
