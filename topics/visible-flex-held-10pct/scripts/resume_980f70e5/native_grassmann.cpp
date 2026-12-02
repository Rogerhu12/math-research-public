// A backward chart sweep followed by full-node tangent recovery on the original stage matrices.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <quadmath.h>
#include <stdexcept>
#include <string>
#include <vector>

constexpr int m = HELD_MODES;
constexpr int k = 2*m;
#if HELD_QUAD
using Real = __float128;
#else
using Real = long double;
#endif
using Square = std::array<Real,m*m>;
using Frame = std::array<Real,k*m>;
using Transfer = std::array<double,k*k>;
using Pivots = std::array<int,m>;

template<class T> void read_items(T* ptr, std::size_t count) {
    if (std::fread(ptr,sizeof(T),count,stdin) != count) throw std::runtime_error("incomplete input");
}
Real mag(Real x) { return x < 0 ? -x : x; }
std::string format(Real x) {
    char s[96];
    quadmath_snprintf(s,sizeof(s),"%.35Qe",static_cast<__float128>(x));
    return s;
}

// Partial-pivot LU solution of A X = rhs, with one or more columns in rhs.
template<int cols> void solve(Square a, Real* rhs) {
    for (int j=0; j<m; ++j) {
        int pivot=j;
        for (int i=j+1; i<m; ++i) if (mag(a[i*m+j])>mag(a[pivot*m+j])) pivot=i;
        if (a[pivot*m+j]==0) throw std::runtime_error("singular chart");
        if (pivot!=j) {
            for(int col=0;col<m;++col) std::swap(a[pivot*m+col],a[j*m+col]);
            for(int col=0;col<cols;++col) std::swap(rhs[pivot*cols+col],rhs[j*cols+col]);
        }
        for (int i=j+1; i<m; ++i) {
            const Real factor=a[i*m+j]/a[j*m+j];
            for(int l=j+1;l<m;++l) a[i*m+l]-=factor*a[j*m+l];
            for(int col=0;col<cols;++col) rhs[i*cols+col]-=factor*rhs[j*cols+col];
        }
    }
    for(int i=m-1;i>=0;--i) for(int col=0;col<cols;++col) {
        for(int j=i+1;j<m;++j) rhs[i*cols+col]-=a[i*m+j]*rhs[j*cols+col];
        rhs[i*cols+col]/=a[i*m+i];
    }
}

Frame stage_image(const Transfer& j, const Frame& b) {
    Frame v{};
    for(int a=0;a<k;++a) for(int l=0;l<k;++l)
        for(int col=0;col<m;++col) v[a*m+col]+=Real(j[a*k+l])*b[l*m+col];
    return v;
}
Frame coordinates(const Frame& v,const Pivots& piv,Square& change) {
    Frame transposed;
    Square at;
    for(int i=0;i<m;++i) for(int j=0;j<m;++j) {
        change[i*m+j]=v[piv[i]*m+j];
        at[j*m+i]=change[i*m+j];
    }
    for(int i=0;i<k;++i) for(int j=0;j<m;++j) transposed[j*k+i]=v[i*m+j];
    solve<k>(at,transposed.data());
    Frame b;
    for(int i=0;i<k;++i) for(int j=0;j<m;++j) b[i*m+j]=transposed[j*k+i];
    return b;
}

int main(int argc,char** argv) {
    if(argc!=3) return 2;
    const int n=std::stoi(argv[1]);
    const std::string path=argv[2];
    std::array<double,m> far;
    Pivots pivot;
    read_items(far.data(),m);
    std::vector<double> scales(n+1);
    read_items(scales.data(),scales.size());
    read_items(pivot.data(),m);
    Frame tail{};
    for(int i=0;i<m;++i){tail[i*m+i]=1;tail[(i+m)*m+i]=far[i];}
    std::vector<Frame> frames(n+1);
    std::vector<Transfer> steps(n);
    std::vector<Square> changes(n);
    Square scratch;
    frames[n]=coordinates(tail,pivot,scratch);
    for(int i=n-1;i>=0;--i) {
        read_items(steps[i].data(),k*k);
        read_items(pivot.data(),m);
        frames[i]=coordinates(stage_image(steps[i],frames[i+1]),pivot,changes[i]);
    }
    Square coord{};
    for(int j=0;j<m;++j) coord[j*m+j]=1;
    Real max_res=0,max_physical=0,max_tangent=0,radial_norm=1;
    std::ofstream binary(path+"/tangents.bin",std::ios::binary),graph(path+"/graph-decimal.txt");
    Frame prev{};
    for(int i=0;i<=n;++i) {
        if(i>0) solve<m>(changes[i-1],coord.data());
        Frame tangent{};
        for(int a=0;a<k;++a) for(int l=0;l<m;++l)
            for(int j=0;j<m;++j) tangent[a*m+j]+=frames[i][a*m+l]*coord[l*m+j];
        const Real weight=Real(scales[0])/Real(scales[i]);
        std::array<double,k*m> rounded;
        for(int a=0;a<k*m;++a) {
            rounded[a]=static_cast<double>(tangent[a]);
            max_tangent=std::max(max_tangent,mag(tangent[a])*weight);
            if(i==0 && a>=m*m) graph<<format(tangent[a])<<'\n';
        }
        binary.write(reinterpret_cast<const char*>(rounded.data()),sizeof(rounded));
        if(i==0) for(int a=0;a<m;++a) for(int j=0;j<m;++j)
            max_res=std::max(max_res,mag(tangent[a*m+j]-Real(a==j)));
        if(i>0) {
            const auto image=stage_image(steps[i-1],tangent);
            for(int a=0;a<k*m;++a) {
                const Real error=mag(prev[a]-image[a]);
                max_res=std::max(max_res,error*Real(scales[0])/Real(scales[i-1]));
                max_physical=std::max(max_physical,error);
            }
            for(int a=0;a<k;++a) {
                Real row=0;
                for(int l=0;l<k;++l) row+=mag(Real(steps[i-1][a*k+l]));
                radial_norm=std::max(radial_norm,1+row*Real(scales[i])/Real(scales[i-1]));
            }
        }
        if(i==n) for(int a=0;a<m;++a) {
            radial_norm=std::max(radial_norm,1+mag(Real(far[a])));
            for(int j=0;j<m;++j)
                max_res=std::max(max_res,weight*mag(tangent[(m+a)*m+j]-Real(far[a])*tangent[a*m+j]));
        }
        prev=tangent;
    }
    if(!binary || !graph) return 3;
    std::printf("%s\n%s\n%s\n%s\n%s\n",format(max_res).c_str(),format(max_physical).c_str(),
                format(max_tangent).c_str(),format(radial_norm).c_str(),
                format(max_res/(1+max_tangent*radial_norm)).c_str());
}
