// Reconstruct every row of a candidate signed congruence in extended precision.
#include <algorithm>
#include <array>
#include <cfloat>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

using Real = long double;
using Vec = std::vector<Real>;
using Four = std::array<Real,4>;
using Small = std::array<Four,4>;
static_assert(LDBL_MANT_DIG >= 64);
static_assert(std::numeric_limits<double>::is_iec559);
constexpr int n = 19602*25, span = 50;
constexpr Real e = 4e-19L;
std::string dir;

std::vector<double> readVector(const std::string& name, size_t size) {
    std::vector<double> v(size);
    std::ifstream file(dir + "/" + name, std::ios::binary);
    if (!file.read(reinterpret_cast<char*>(v.data()), size*sizeof(double)) ||
        file.peek() != std::char_traits<char>::eof()) throw std::runtime_error("invalid "+name);
    return v;
}
Real finite(Real x) {
    if (!std::isfinite(x)) throw std::runtime_error("nonfinite arithmetic");
    return x;
}
Real maximum(Real x, Real y) { return std::max(finite(x),finite(y)); }
struct Core {
    int negative=0;
    Real norm=0, assembly=0;
    Four border{};
    Small gram{}, size{};
};

Core factorCore(const std::string& key, int sign, Real shift, Real m0,
                const std::vector<double>& mass, const std::vector<double>& massError,
                const std::array<std::vector<double>,4>& c) {
    const auto a=readVector(key,size_t(n)*span), ae=readVector(key+"e",n);
    Vec L(size_t(n)*span), D(n), err(n);
    std::array<Vec,4> rows;
    for(auto& r:rows)r.resize(n);
    const Real half=1/std::sqrt(2.L);
    auto coupling=[&](int h,int i) {
        return Real(c[h][i])*half*(h<2?sign:(h==2?1.L/16:1.L));
    };
    Core out;
    // During factorization the outer four rows share these physical pivots.
    for(int i=0;i<n;i++) {
        int lo=std::max(0,i-span+1); auto off=size_t(i)*span;
        for(int j=lo;j<=i;j++) {
            auto ij=off+i-j; Real x=sign*Real(a[ij])-shift*Real(mass[ij]);
            for(int k=lo;k<j;k++) x-=L[off+i-k]*D[k]*L[size_t(j)*span+j-k];
            if(i==j){if(!finite(x))throw std::runtime_error("zero pivot");L[off]=1;D[i]=x;out.negative+=x<0;}
            else L[ij]=x/D[j];
        }
        for(int h=0;h<4;h++) {
            Real x=coupling(h,i);
            for(int k=lo;k<i;k++) x-=L[off+i-k]*D[k]*rows[h][k];
            rows[h][i]=x/D[i];
        }
    }
    // No inertia is inferred from the signs before this complete residual audit.
    for(int i=0;i<n;i++) {
        int lo=std::max(0,i-span+1); auto off=size_t(i)*span;
        for(int j=lo;j<=i;j++){
            auto ij=off+i-j;Real aa=sign*Real(a[ij]),mm=shift*Real(mass[ij]);
            Real d=aa-mm,b=std::abs(aa)+std::abs(mm);
            for(int k=lo;k<=j;k++){
                Real z=L[off+i-k]*D[k]*L[size_t(j)*span+j-k];d-=z;b+=std::abs(z);
            }
            Real rad=(std::abs(d)+(span+12)*e*b+1e-220L)/m0;
            err[i]+=rad;if(i!=j)err[j]+=rad;
        }
        for(int h=0;h<4;h++){
            Real d=coupling(h,i),b=std::abs(d);
            for(int k=lo;k<=i;k++){
                Real z=L[off+i-k]*D[k]*rows[h][k];d-=z;b+=std::abs(z);
            }
            Real rad=(std::abs(d)+(span+12)*e*b+1e-220L)/std::sqrt(m0);
            err[i]+=rad;out.border[h]+=rad;
        }
    }
    for(int i=0;i<n;i++) {
        Real v=(ae[i]+shift*massError[i])/m0;
        out.assembly=maximum(out.assembly,v);out.norm=maximum(out.norm,err[i]+v);
    }
    // At most 64 sequential products per block and 13 balanced summation levels.
    for(int h=0;h<4;h++)for(int k=0;k<=h;k++){
        Vec sums,abss;
        for(int j=0;j<n;j+=64){Real x=0,b=0;
            for(int i=j;i<std::min(n,j+64);i++){Real z=rows[h][i]*D[i]*rows[k][i];x+=z;b+=std::abs(z);}
            sums.push_back(x);abss.push_back(b);
        }
        for(size_t active=sums.size();active>1;active=(active+1)/2)
            for(size_t j=0;j<active;j+=2){
                sums[j/2]=sums[j]+(j+1<active?sums[j+1]:0);
                abss[j/2]=abss[j]+(j+1<active?abss[j+1]:0);
            }
        out.gram[h][k]=out.gram[k][h]=finite(sums[0]);
        out.size[h][k]=out.size[k][h]=finite(abss[0]);
    }
    return out;
}

int main(int argc,char**argv) {
    if(argc!=3) return 2;
    dir=argv[1]; int units=std::stoi(argv[2]);
    const Real shift=std::ldexp(Real(units),-22), young=std::ldexp(1.L,-19);
    const Real m0=readVector("massfloor",1)[0]*(1-1e-15L);
    const auto mass=readVector("mass",size_t(n)*span),me=readVector("masse",n);
    std::array<std::vector<double>,4> c;
    for(int j=0;j<4;j++) c[j]=readVector("col"+std::to_string(j),n);
    // The two explicit outward column norms were freshly enclosed by the signed element run.
    const auto exactPrice=readVector("columnprice",2);
    if(!(exactPrice[0]<.000074050L && exactPrice[1]<.000085160L))return 3;
    const Four par={0,0,.000074050L,.000085160L};
    const Real s=shift+young+2.001e-8L;
    const Core plus=factorCore("lo",1,s,m0,mass,me,c), minus=factorCore("hi",-1,s,m0,mass,me,c);
    Small A{},L{};Four D{},diag{};
    int neg=plus.negative+minus.negative;
    for(int i=0;i<4;i++){
        diag[i]=-shift-2*par[i]*par[i]*(1+1e-12L)/young;
        for(int j=0;j<4;j++) A[i][j]=(i==j?diag[i]:0)-plus.gram[i][j]-minus.gram[i][j];
    }
    for(int i=0;i<4;i++)for(int j=0;j<=i;j++){
        Real x=A[i][j];for(int k=0;k<j;k++)x-=L[i][k]*D[k]*L[j][k];
        if(i==j){if(!finite(x))return 4;L[i][i]=1;D[i]=x;neg+=x<0;}else L[i][j]=x/D[j];
    }
    Real worst=maximum(plus.norm,minus.norm);
    for(int i=0;i<4;i++){Real row=plus.border[i]+minus.border[i];
        for(int j=0;j<4;j++){Real d=A[i][j],b=(i==j?std::abs(diag[i]):0)+plus.size[i][j]+minus.size[i][j];
            for(int k=0;k<=std::min(i,j);k++){Real z=L[i][k]*D[k]*L[j][k];d-=z;b+=std::abs(z);}
            row+=std::abs(d)+100*e*b+1e-215L;
        }
        worst=maximum(worst,row);
    }
    worst=worst*(1+1e-9L)+3e-12L;
    // An extra 1e-14 on the reported endpoints covers decimal printing.
    std::cout<<std::setprecision(18)<<"EXTENDED_ARROW "<<units<<" "<<neg<<" "<<plus.negative<<" "<<minus.negative
             <<" "<<shift<<" "<<worst+1e-14L<<" "<<(neg==n+2?std::max(0.L,shift-worst-1e-14L):0)
             <<" "<<maximum(plus.assembly,minus.assembly)+1e-14L<<std::endl;
}
