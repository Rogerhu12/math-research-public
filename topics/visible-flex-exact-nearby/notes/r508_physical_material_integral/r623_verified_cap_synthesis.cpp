// Physical trigonometric synthesis with a fixed binary64 butterfly order.
#include <algorithm>
#include <cmath>
#include <complex>
#include <limits>
#include <vector>

namespace {
using C = std::complex<double>;

struct PositiveRoots {
    int count = 0;
    std::vector<int> reversed;
    std::vector<C> twiddle, line;

    void prepare(int n) {
        if (count == n) return;
        count = n;
        reversed.assign(n, 0);
        twiddle.resize(n / 2);
        line.resize(n);
        for (int k = 1; k < n; ++k)
            reversed[k] = (reversed[k / 2] >> 1) + ((k % 2) * (n / 2));
        // Nearest quadrant leaves |x| <= pi/4. The integer quotient and
        // division by n are exact. Binary64 pi differs from pi by < 2^-52.
        constexpr double pi = 0x1.921fb54442d18p+1;
        for (int k = 0; k < n/2; ++k) {
            const int quadrant = (4*k+n/2)/n;
            const double x = (2*pi/n)*(k-quadrant*(n/4));
            const double z = -x*x;
            double ct=1, st=x, cs=ct, sn=st;
            for (int j = 1; j <= 13; ++j) {
                ct *= z / ((2*j-1)*(2*j));
                st *= z / ((2*j)*(2*j+1));
                cs += ct;
                sn += st;
            }
            if (quadrant==0) twiddle[k] = {cs,sn};
            else if (quadrant==1) twiddle[k] = {-sn,cs};
            else twiddle[k] = {-cs,-sn};
        }
    }
};
}

extern "C" int cap_synthesis(int n,int nm,int rows,const double* a,
                              const int* sine,double* out) {
    static_assert(std::numeric_limits<double>::is_iec559);
    if (n<8 || n>65536 || (n&(n-1)) || nm>n/2 || nm<=0 || rows<1) return 1;
    static thread_local PositiveRoots plan;
    plan.prepare(n);
    for (int r = 0; r<rows; ++r) {
        std::fill(plan.line.begin(),plan.line.end(),C(0.,0.));
        plan.line[0] = sine[r] ? 0. : a[r*nm];
        for (int k=1;k<nm;++k) {
            const double half=.5*a[r*nm+k];
            const C v = sine[r] ? C(0.,-half) : C(half,0.);
            plan.line[plan.reversed[k]]=v;
            plan.line[plan.reversed[n-k]]=conj(v);
        }
        for (int stride=2;stride<=n;stride*=2) {
            for (int j=0;j<stride/2;++j) {
                const C w=plan.twiddle[j*(n/stride)];
                for (int k=j;k<n;k+=stride) {
                    const C u=plan.line[k], v=w*plan.line[k+stride/2];
                    plan.line[k]=u+v;
                    plan.line[k+stride/2]=u-v;
                }
            }
        }
        for (int k=0;k<n;++k) out[r*n+k]=plan.line[k].real();
    }
    return 0;
}
