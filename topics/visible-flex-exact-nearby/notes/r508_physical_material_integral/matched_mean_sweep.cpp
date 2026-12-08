// Signed two-ended compact material mean sweep. The pole and cap rows are external.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <vector>

struct Slab {
    double h, a, c, d, ga, gc, gd;
    struct Pole { double l, m, q, w, v; } p[3];
};
static_assert(sizeof(Slab)==22*sizeof(double));

struct Ray {
    double x=1, y=0, lognorm=0, shear=0, inverseSquare=1;
    double normCharge=0;
};

void half(const std::vector<Slab>& panels, int start, int stop, int direction,
          int first, std::vector<Ray>& rays, double& minPivot) {
    const int count=rays.size(); std::vector<double> k(count),k2(count);
    for(int n=0;n<count;++n){
        double g=3.*(first+n);k2[n]=g*g;k[n]=std::sqrt(1+k2[n]);
    }
    for(int i=start;i!=stop;i+=direction) {
        const auto& b=panels[i];
        for(int n=0;n<count;++n) {
            double z=(b.h*b.h)*k2[n];
            double a=b.a+z*b.ga, c=b.c+z*b.gc, d=b.d+z*b.gd;
            for(const auto& p:b.p) {
                double den=1+z*p.l;
                if(!(den>0))throw std::runtime_error("invalid bubble pivot");
                double x=p.m+z*p.w,y=p.q+z*p.v,inv=1/den;
                a-=x*x*inv; c-=x*y*inv; d-=y*y*inv;
            }
            const double off=.25*a-d, hk=b.h*k[n];
            minPivot=std::min(minPivot,-off);
            if(!(off<0))throw std::runtime_error("invalid two-port pivot");
            const double io=1/off;
            double A=-(.25*a+d-c)*io,B=-hk*io;
            double C=(c*c-a*d)*io/hk,D=-(.25*a+d+c)*io;
            if(direction<0){std::swap(A,D); B=-B; C=-C;}
            auto& r=rays[n];
            double u=A*r.x+B*r.y,v=C*r.x+D*r.y,m=u*u+v*v;
            double nrm=std::sqrt(m);
            // For F=e^s u e1^T + (e^s q u+e^(-s) Ju)e2^T.
            // Keep q and log amplitude even in an evanescent wing.
            r.shear+=r.inverseSquare*(u*(-A*r.y+B*r.x)+v*(-C*r.y+D*r.x))/m;
            r.inverseSquare/=m;
            r.x=u/nrm;r.y=v/nrm;r.lognorm+=.5*std::log(m);
        }
    }
}

int main(int argc,char**argv){
    if(argc!=5)return 2;
    std::filesystem::path folder=argv[1];int first=std::stoi(argv[2]),last=std::stoi(argv[3]);
    int n=0,cut=0;std::ifstream(folder/"mean-matrix.meta")>>n>>cut;
    if((n!=218467&&n!=218468)||!(cut>0&&cut<n))throw std::runtime_error("clock");
    std::vector<Slab> p(n);
    std::ifstream in(folder/"mean-matrix.bin",std::ios::binary);
    in.read(reinterpret_cast<char*>(p.data()),p.size()*sizeof(Slab));
    if(!in)throw std::runtime_error("incomplete physical factors");
    std::ofstream out(argv[4],std::ios::binary);
    std::vector<std::pair<double,int>> ranked;
    double minPivot=1e100;
    for(int base=first;base<=last;base+=128){
        int count=std::min(128,last-base+1);std::vector<Ray>L(count),R(count);
        half(p,0,cut,1,base,L,minPivot);
        half(p,n-1,cut-1,-1,base,R,minPivot);
        for(int i=0;i<count;++i){
            const auto& l=L[i];const auto& r=R[i];
            double det=l.x*r.y-l.y*r.x;
            std::array<double,10> row{double(base+i),l.x,l.y,l.lognorm,l.shear,r.x,r.y,r.lognorm,r.shear,det};
            for(auto t:row)if(!std::isfinite(t)) throw std::runtime_error("unstable ray");
            ranked.emplace_back(std::abs(det),base+i);
            out.write(reinterpret_cast<const char*>(row.data()),sizeof(row));
        }
    }
    std::sort(ranked.begin(),ranked.end());
    std::cout<<std::setprecision(15)<<"carriers "<<first<<" "<<last<<" min-negative-off "<<minPivot;
    for(size_t i=0;i<std::min<size_t>(8,ranked.size());++i)
        std::cout<<" | "<<ranked[i].second<<" "<<ranked[i].first;
    std::cout<<"\n";
}
