// Interval evaluation of the two homogeneous Gauss Taylor coefficients at physical angles.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstddef>
#include <limits>

namespace {
struct Interval {
    double c, r;
    Interval(double value=0., double radius=0.) : c(value),r(radius) {}
    double mag() const {return std::abs(c)+r;}
};
constexpr double eps=8e-15;
constexpr double tiny=1e-170;
Interval rounded(double c,double r){return {c,r+(std::abs(c)+r)*eps+tiny};}
Interval operator+(Interval a, Interval b){return rounded(a.c+b.c,a.r+b.r);}
Interval operator-(Interval a, Interval b){return rounded(a.c-b.c,a.r+b.r);}
Interval operator*(Interval a, Interval b){
    return rounded(a.c*b.c,std::abs(a.c)*b.r+std::abs(b.c)*a.r+a.r*b.r);
}
Interval times(double a,Interval b){return rounded(a*b.c,std::abs(a)*b.r);}
struct Quadratic {
    std::array<Interval,3> c;
};
struct Linear {
    std::array<Interval,2> c;
};
struct Cubic {
    std::array<Interval,4> c;
};
Quadratic product(Linear a,Linear b){
    return {{a.c[0]*b.c[0],a.c[0]*b.c[1]+a.c[1]*b.c[0],a.c[1]*b.c[1]}};
}
Cubic product(Quadratic a,Linear b){
    return {{a.c[0]*b.c[0],a.c[0]*b.c[1]+a.c[1]*b.c[0],
             a.c[1]*b.c[1]+a.c[2]*b.c[0],a.c[2]*b.c[1]}};
}
}

// geo[g,center/radius,angle]: w^2,1/w^2,u,X,M,C,K,p,a,1/W,J,F.
// wave[time,coordinate,center/radius,angle]: fixed meridian derivatives for two C2
// directions and the two original test values. Nodes and weights are normalized to [0,1].
extern "C" int meridian_gauss_coefficients(int angles,int n,const double* geo,const double* wave,
                                          const double* weights,double* centers,double* errors){
    static_assert(std::numeric_limits<double>::is_iec559);
    if(angles<3||n<25)return 1;
    constexpr int rows=14;
    std::array<long double,rows> sum{},rad{},abssum{};
    for(int j=0;j<n;++j){
        const long double g=weights[j], outer=std::sqrt(g)*(1+2e-15L);
        if(!(g>0 && g<1))return 2;
        std::array<long double,rows> total{},re{},am{};
        for(int i=0;i<angles;++i){
            auto coefficient=[&](int k){return Interval(geo[(2*k)*angles+i],geo[(2*k+1)*angles+i]);};
            auto trial=[&](int k){
                auto off=std::size_t(j)*rows*2*angles+std::size_t(2*k)*angles+i;
                return Interval(wave[off],wave[off+angles]);
            };
            const Interval w2=coefficient(0),iw=coefficient(1),u=coefficient(2),
                X=coefficient(3),M=coefficient(4),C=coefficient(5),K=coefficient(6),
                p=coefficient(7),a=coefficient(8),inv=coefficient(9),J=coefficient(10),F=coefficient(11);
            Linear R,P,A,S,L,H,T,f1;
            for(int k=0;k<2;++k){
                int z=6*k;
                R.c[k]=trial(z);P.c[k]=trial(z+1);A.c[k]=trial(z+2);
                S.c[k]=iw*(trial(z+3)-u*P.c[k]);
                L.c[k]=iw*(trial(z+4)-u*A.c[k]);
                H.c[k]=iw*(trial(z+5)+u*P.c[k]);
                T.c[k]=R.c[k]-iw*(p*P.c[k]+a*A.c[k]);
                f1.c[k]=C*S.c[k]+X*H.c[k]-times(2.,M*L.c[k]+K*T.c[k]);
            }
            const auto PP=product(P,P),AA=product(A,A),SH=product(S,H),LL=product(L,L),
                       TT=product(T,T),Tf=product(T,f1);
            Quadratic f2,B,N2;
            const Interval J1=J*inv,J2=J1*inv,J3=J2*inv;
            Quadratic U;
            for(int k=0;k<3;++k){
                U.c[k]=iw*(PP.c[k]+AA.c[k]);
                f2.c[k]=SH.c[k]-LL.c[k]+K*U.c[k];
                B.c[k]=times(1.5,J1*U.c[k])+times(7.5,J2*TT.c[k]);
                N2.c[k]=w2*(J*f2.c[k]-times(3.,J1*Tf.c[k])+F*B.c[k]);
            }
            const auto qf=product(f2,T),fb=product(B,f1),uT=product(U,T),t3=product(TT,T);
            Cubic N3;
            for(int k=0;k<4;++k)
                N3.c[k]=w2*(fb.c[k]-times(3.,J1*qf.c[k])-F*(times(7.5,J2*uT.c[k])+times(17.5,J3*t3.c[k])));
            const long double angular=(i==0||i+1==angles)?.5L:1.L;
            for(int t=0;t<2;++t){
                Interval test=trial(12+t);
                for(int k=0;k<7;++k){
                    auto x=test*(k<3?N2.c[k]:N3.c[k-3]);const int row=7*t+k;
                    total[row]+=angular*x.c;re[row]+=angular*x.r;am[row]+=angular*x.mag();
                }
            }
        }
        for(int k=0;k<rows;++k){sum[k]+=g*total[k];rad[k]+=outer*re[k];abssum[k]+=outer*am[k];}
    }
    for(int k=0;k<rows;++k){
        centers[k]=double(sum[k]/(angles-1));errors[k]=double((rad[k]+abssum[k]*2e-12L)/(angles-1))*(1+2e-12)+tiny;
        if(!std::isfinite(centers[k])||!std::isfinite(errors[k])||errors[k]<0)return 3;
    }
    return 0;
}
