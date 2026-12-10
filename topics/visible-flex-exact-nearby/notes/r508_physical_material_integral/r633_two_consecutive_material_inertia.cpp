// Continuous two-cosine form. The zero-end radial functions are eliminated
// between two explicit energy enclosures, preserving both off-diagonal signs.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>
using R=long double;

struct Mat { R x,y,z,t; };
Mat operator+(Mat a,Mat b){return {a.x+b.x,a.y+b.y,a.z+b.z,a.t+b.t};}
Mat operator-(Mat a,Mat b){return {a.x-b.x,a.y-b.y,a.z-b.z,a.t-b.t};}
Mat operator*(R s,Mat a){return {s*a.x,s*a.y,s*a.z,s*a.t};}
Mat operator*(Mat a,Mat b){return {a.x*b.x+a.y*b.z,a.x*b.y+a.y*b.t,a.z*b.x+a.t*b.z,a.z*b.y+a.t*b.t};}
Mat diag(R a,R b){return {a,0,0,b};}
Mat sym(Mat a){R b=(a.y+a.z)/2;return {a.x,b,b,a.t};}
Mat tr(Mat a){return {a.x,a.z,a.y,a.t};}
R norm(Mat a){return std::max(std::abs(a.x)+std::abs(a.y),std::abs(a.z)+std::abs(a.t));}
R det(Mat a){return a.x*a.t-a.y*a.z;}
Mat inv(Mat a){R d=det(a);return (1/d)*Mat{a.t,-a.y,-a.z,a.x};}
struct Cell { double x[29]; };
struct Bounds {
    R lo[5]{}, hi[5]{},radial=0,angle=0,potential=0,h=0;
    void add(const Bounds& b){
       if(h==0){*this=b;return;}
       for(int k=0;k<5;k++){lo[k]=std::min(lo[k],b.lo[k]);hi[k]=std::max(hi[k],b.hi[k]);}
       radial=std::max(radial,b.radial);angle=std::max(angle,b.angle);
       potential=std::max(potential,b.potential);h+=b.h;
    }
};
struct Chain {
    int sign;
    int physical;
    R gap;
    bool fixed;
    unsigned long long processed=0;
    long long neg=0;
    R minRel=1,maxEta=0,maxPivotPad=0;
    Mat right{},off{},pivot{};
    void count(Mat p) {
        R s=norm(p),d=det(p);
        if(s<=0 || !std::isfinite(s) || std::abs(d)<1e-15L*s*s)
            throw std::runtime_error("cannot decide pivot inertia");
        minRel=std::min(minRel,std::abs(d)/(s*s));
        neg+=d<0?1:(p.x+p.t<0?2:0);
        pivot=p;
    }
    void step(Mat d,bool firstInterior) {
        Mat m=sym(d); R pad=2e-16L*(1+norm(d));
        if(!firstInterior){
            Mat pi=inv(pivot);
            R k=norm(pivot)*norm(pi), base=norm(off)*norm(tr(off))*norm(pi);
            pad+=1e-16L*(1+k)*(1+base);
            m=sym(m-tr(off)*pi*off);
            maxPivotPad=std::max(maxPivotPad,pad/(1+norm(m)));
        }
        count(m+R(sign)*diag(pad,pad));
    }
    void emit(const Bounds& v){
        if(v.h==0)return;
        R m[5],w[5];
        for(int k=0;k<5;k++){m[k]=(v.lo[k]+v.hi[k])/2;w[k]=(v.hi[k]-v.lo[k])/2+2e-13L;}
        const R n=physical,nn=n+3,h=v.h;
        const R ad=v.radial+w[0]+w[1]+w[2]+gap, gd=v.angle+w[3]+w[4]+w[2]+gap;
        const R a0=-m[0]+sign*ad, a1=-m[1], amin=a0-std::abs(a1);
        if(amin<=0)throw std::runtime_error("radial ellipticity");
        Mat a{a0,a1,a1,a0},ai=inv(a);
        Mat b{0,nn*m[2],-n*m[2],0};
        Mat c{-n*n*m[3],-n*nn*m[4],-n*nn*m[4],-nn*nn*m[3]};
        c=c+R(sign)*diag(n*n*gd+v.potential+gap,nn*nn*gd+v.potential+gap);
        R eta=2*h*norm(b)/(3.14L*amin)+h*h*norm(c)/(3.14L*3.14L*amin);
        eta=eta*(1+2e-14L)+1e-16L;
        if(eta>=.8L)throw std::runtime_error("zero-end comparison");
        maxEta=std::max(maxEta,eta);
        // Normalize the Schur matrix by h. Coordinates are midpoint m and
        // endpoint increment D. h B and h² C stay uniformly bounded here.
        Mat bh=h*b,ch=h*h*c,sk=tr(bh)-bh;
        Mat ca=ch*ai, r=sym(ca*ch);
        R f=1/(1+sign*eta);
        Mat mm=sym(ch-(f/12)*r);
        Mat md=tr(bh)-(f/12)*(ca*sk);
        Mat dd=sym(a+(1.L/12)*ch-(f/12)*(tr(sk)*ai*sk)-(f/720)*r);
        Mat left=sym((1.L/4)*mm-(1.L/2)*(md+tr(md))+dd);
        Mat next=sym((1.L/4)*mm+(1.L/2)*(md+tr(md))+dd);
        Mat edge=(1.L/4)*mm+(1.L/2)*(md-tr(md))-dd;
        // Covers every arithmetic entry in the 4x4 congruence and elimination
        // of the zero-end comparison, in PSD order before dividing by h.
        R size=1+norm(a)+norm(bh)+norm(ch)+norm(r)
                   +(norm(ch)+norm(sk))*(norm(ch)+norm(sk))*norm(ai);
        R charge=1e-13L*size*(1+norm(a)/amin)/(1-eta);
        left=(1/h)*(left+R(sign)*diag(charge,charge));
        next=(1/h)*(next+R(sign)*diag(charge,charge));
        edge=(1/h)*edge;
        if(processed==0){if(!fixed) count(left);}
        else step(right+left,fixed && processed==1);
        right=next;off=edge;++processed;
    }
    void end(){if(!fixed)step(right,false);}
};
void run(const std::vector<Cell>& cells,int index,int mesh,R gap,int sign){
    R n=3*R(index+1);
    Chain chain{sign,3*index,gap,sign==1};
    Bounds group;
    for(auto& cell:cells){
        auto p=cell.x;
        R h0=R(p[1])-p[0], native=R(p[3])-p[2],am[5],slope[5];
        const double* c[5]={p+4,p+15,p+19,p+8,p+23};
        for(int i=0;i<5;i++){
            am[i]=std::abs(c[i][0])+std::abs(c[i][1])+std::abs(c[i][2])+std::abs(c[i][3]);
            slope[i]=std::abs(c[i][1])+2*std::abs(c[i][2])+3*std::abs(c[i][3]);
        }
        if(p[1]<=4.60 || p[0]>=6.40){
            // Lower form on both omitted complete wings is positive. The
            // upper trials are extended by zero across the two inner cuts.
            R xc=2*((R(p[0])-p[2])+h0/2)/native-1;
            R center[5],radius[5],mx[5];
            for(int i=0;i<5;i++){
                center[i]=((R(c[i][3])*xc+c[i][2])*xc+c[i][1])*xc+c[i][0];
                radius[i]=slope[i]*(h0/native+1e-10L)+1e-10L;
                mx[i]=std::abs(center[i])+radius[i];
            }
            R a=-center[0]-radius[0]-mx[1]-p[12]-p[27]-gap-1e-10L;
            R g=-center[3]-radius[3]-mx[4]-p[13]-p[28]-gap-(p[14]+gap)/((n-3)*(n-3))-1e-10L;
            if(a<=0 || g<=0 || a*g <= mx[2]*mx[2]+1e-10L)throw std::runtime_error("positive wing");
            continue;
        }
        R alo=-c[0][0]-(am[0]-std::abs(c[0][0]))-am[1]-p[12]-p[27]-gap-1e-11L;
        if(alo<=0)throw std::runtime_error("bank radial lower enclosure");
        R G=am[3]+am[4]+p[13]+p[28]+gap;
        int pieces=std::max(1,int(std::ceil(mesh*h0*(n*std::sqrt(G/alo)+n*am[2]/alo+1))));
        R h=h0/pieces;
        for(int t=0;t<pieces;t++){
            R x=2*((R(p[0])-p[2])+(t+.5L)*h)/native-1;
            if(std::abs(x)>1.00000001L)throw std::runtime_error("cubic chart");
            Bounds v;v.h=h; v.radial=p[12]+p[27]+1e-16L;
            v.angle=p[13]+p[28]+1e-16L;v.potential=p[14];
            for(int i=0;i<5;i++){
                R val=((R(c[i][3])*x+c[i][2])*x+c[i][1])*x+c[i][0];
                R e=slope[i]*(h/native+2e-13L)+2e-13L;
                v.lo[i]=val-e;v.hi[i]=val+e;
            }
            if(group.h>=1e-11L && h>=1e-11L){chain.emit(group);group=Bounds{};}
            group.add(v);
        }
    }
    chain.emit(group);chain.end();
    std::cout<<index<<' '<<sign<<' '<<chain.neg<<' '<<chain.processed<<' '
             <<chain.minRel<<' '<<chain.maxEta<<' '<<chain.maxPivotPad<<std::endl;
}
int main(int argc,char** argv){
    if(argc<5||std::numeric_limits<R>::digits<63)return 2;
    std::ifstream in(argv[1],std::ios::binary);
    std::vector<Cell> cells;Cell c;while(in.read((char*)&c,sizeof(c)))cells.push_back(c);
    if(cells.size()!=13776)return 3;
    std::cout<<std::setprecision(14);
    for(int sign:{-1,1})run(cells,std::atoi(argv[2]),std::atoi(argv[3]),std::strtold(argv[4],nullptr),sign);
}
