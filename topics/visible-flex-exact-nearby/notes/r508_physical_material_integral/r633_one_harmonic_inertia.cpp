#include <algorithm>
#include <cmath>
#include <cstddef>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>
using R = long double;
struct Cell { double d[15]; };
struct State {
    R last = 0;
    long long count = 0, processed = 0;
    R minimumRelative = 1;
};
const R pad = 2e-15L;
R bound(R d, R a, int sign) { return d + sign * (pad * (1 + a) + 1e-30L); }
R poly(const double* coeff, R x) {
    return ((R(coeff[3])*x+coeff[2])*x+coeff[1])*x+coeff[0];
}
std::pair<R,R> intervalTerm(R a, R q, R h) {
    R t=q*h*h/a;
    if (std::abs(t)>.80L || a<=0 || h<=0) throw std::runtime_error("constant-cell gate");
    R c=1, s=1, tc=1, ts=1;
    for(int k=1;k<=10;k++){
        tc *= t/(R((2*k-1)*(2*k))); ts *= t/(R((2*k)*(2*k+1)));
        c+=tc;s+=ts;
    }
    return {a/h*c/s,-a/h/s};
}
int run(const std::vector<Cell>& cells, int J, R gap, int sign, int mesh, bool fixedEnds) {
    const R n=3*R(J);
    State st;
    R previousDiag=0, previousOff=0;
    long long tiny=0;
    auto emit = [&](R a, R q, R h) {
        auto [d,off]=intervalTerm(a,q,h);
        // f=C/S and g=1/S have relative error <2e-15 on [-.8,.8],
        // including truncated series tail and primitive roundoff.
        R charge=5*pad*(1+std::abs(d)+std::abs(off));
        R diag=d+sign*charge;
        if(st.processed==0) {
            if(!fixedEnds){st.last=diag;st.count+=(st.last<0);}
        } else {
            R diagonal=previousDiag+diag;
            R term=(fixedEnds&&st.processed==1)?0:previousOff*previousOff/st.last;
            R pivot=bound(diagonal-term,std::abs(diagonal)+std::abs(term),sign);
            if(std::abs(pivot)<1e-30L || !std::isfinite(pivot)) throw std::runtime_error("signed pivot");
            st.minimumRelative=std::min(st.minimumRelative,std::abs(pivot)/(1+std::abs(diagonal)+std::abs(term)));
            st.count+=(pivot<0);st.last=pivot;
        }
        previousDiag=diag;previousOff=off;st.processed++;
    };
    R groupA=0,groupQ=0,groupH=0;
    for (const Cell& cell:cells) {
        auto v=cell.d;
        R width=R(v[1])-v[0], original=R(v[3])-v[2];
        const double *dc=v+4,*gc=v+8;
        R dl=std::abs(dc[1])+2*std::abs(dc[2])+3*std::abs(dc[3]);
        R gl=std::abs(gc[1])+2*std::abs(gc[2])+3*std::abs(gc[3]);
        R etaD=v[12]+gap, etaG=v[13]+gap;
        R aLo=-dc[0]-std::abs(dc[1])-std::abs(dc[2])-std::abs(dc[3])-etaD;
        R qHi=(std::abs(gc[0])+std::abs(gc[1])+std::abs(gc[2])+std::abs(gc[3])+etaG)*n*n+v[14]+gap;
        if (aLo<=0) throw std::runtime_error("global radial sign");
        int pieces=std::max(1,(int)std::ceil(mesh*width*std::sqrt(qHi/aLo)));
        R h=width/pieces;
        R ex=2e-13L+h/original;
        for(int j=0;j<pieces;j++) {
            R x=2*((R(v[0])-v[2])+R(j+.5L)*h)/original-1;
            if(std::abs(x)>1.00000001L) throw std::runtime_error("native slab");
            R nomA=-poly(dc,x),nomG=-poly(gc,x);
            R a=nomA+sign*(etaD+dl*ex+2e-13L);
            R q=nomG*n*n+sign*((etaG+gl*ex+2e-13L)*n*n+v[14]+gap);
            if (groupH>0 && groupH>=1e-11L && h>=1e-11L) { emit(groupA,groupQ,groupH); groupH=0; }
            if (groupH==0) { groupA=a; groupQ=q; }
            else if(sign<0){groupA=std::min(a,groupA);groupQ=std::min(q,groupQ);}
            else{groupA=std::max(a,groupA);groupQ=std::max(q,groupQ);}
            groupH+=h;
            if(h<1e-11L)tiny++;
        }
    }
    if(groupH>0)emit(groupA,groupQ,groupH);
    if(!fixedEnds) {
        R delta=previousOff*previousOff/st.last;
        st.last=bound(previousDiag-delta,std::abs(previousDiag)+std::abs(delta),sign);
        st.count+=(st.last<0);
    }
    if(st.last==0||!std::isfinite(st.last))throw std::runtime_error("end pivot");
    std::cout << J << ' ' << double(gap) << ' ' << sign << ' ' << fixedEnds << ' ' << st.count << ' ' << st.processed << ' ' << tiny << ' ' << double(st.minimumRelative) << ' ' << double(st.last) << '\n';
    return 0;
}
int main(int argc,char** argv) {
   if(argc!=5 || sizeof(R)<10 || std::numeric_limits<R>::digits<63) return 2;
   std::ifstream f(argv[1],std::ios::binary);
   std::vector<Cell> cells; Cell c;while(f.read((char*)&c,sizeof(c)))cells.push_back(c);
   if(cells.size()!=13776)return 3;
   int J=std::atoi(argv[2]),mesh=std::atoi(argv[4]);R gap=std::strtold(argv[3],nullptr);
   std::cout << std::setprecision(19);
   for(int sign:{-1,1})run(cells,J,gap,sign,mesh,sign==1);
}
