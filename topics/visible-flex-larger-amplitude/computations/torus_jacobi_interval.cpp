// Outward interval Taylor evaluation of both Dirichlet returns and their Jacobian.
// Compile with -std=c++17 -O3 -fno-fast-math -ffp-contract=off.
// stdin carries K, K cosine coefficients, and an unused positive vertical scale.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

namespace {
const double infinity = std::numeric_limits<double>::infinity();
double lower(double x) { return std::nextafter(x,-infinity); }
double upper(double x) { return std::nextafter(x,infinity); }

struct I {
    double l,h;
    I(double v=0):l(v),h(v) {}
    I(double a,double b):l(a),h(b) {}
};
I operator+(I a,I b) { return {lower(a.l+b.l),upper(a.h+b.h)}; }
I operator-(I a) { return {-a.h,-a.l}; }
I operator-(I a,I b) { return a+(-b); }
I operator*(I a,I b) {
    double t[]={a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h};
    return {lower(*std::min_element(t,t+4)),upper(*std::max_element(t,t+4))};
}
I operator/(I a,I b) {
    if(b.l<=0 && b.h>=0) throw std::runtime_error("zero interval divisor");
    return a*I(lower(1/b.h),upper(1/b.l));
}
double mag(I a) { return std::max(std::abs(a.l),std::abs(a.h)); }
I center(double v,double e) { return {lower(v-e),upper(v+e)}; }
I extend(I a,double e) { return a+I(-e,e); }
const I pi(3.141592653589793,3.1415926535897936);

struct D {
    I x,p,q;
    D(I a=I(0)):x(a) {}
    D(I a,I b,I c):x(a),p(b),q(c) {}
};
D operator+(D a,D b) { return {a.x+b.x,a.p+b.p,a.q+b.q}; }
D operator-(D a) { return {-a.x,-a.p,-a.q}; }
D operator-(D a,D b) { return a+(-b); }
D operator*(D a,D b) { return {a.x*b.x,a.x*b.p+a.p*b.x,a.x*b.q+a.q*b.x}; }
D operator*(D a,I b) { return {a.x*b,a.p*b,a.q*b}; }
D operator/(D a,I b) { return a*(I(1)/b); }
D operator/(D a,D b) {
    I x=a.x/b.x;
    return {x,(a.p-x*b.p)/b.x,(a.q-x*b.q)/b.x};
}

constexpr int order=21;
using Poly=std::array<D,order+1>;
using Trig=std::array<I,order+1>;
Poly product(const Poly&a,const Trig&b) {
    Poly c;
    for(int i=0;i<=order;i++) for(int j=0;j<=i;j++) c[i]=c[i]+a[j]*b[i-j];
    return c;
}
Poly quotient(const Poly&a,const Poly&b) {
    Poly c;
    for(int i=0;i<=order;i++) {
        D value=a[i];
        for(int j=1;j<=i;j++) value=value-b[j]*c[i-j];
        c[i]=value/b[0];
    }
    return c;
}
I sin_series(I a,bool cosine) {
    I term=cosine?I(1):a,sum=term,x2=a*a;
    int offset=cosine?0:1;
    for(int j=1;j<=11;j++) {
        term=-(term*x2)/I((2*j+offset-1)*(2*j+offset));
        sum=sum+term;
    }
    term=term*x2/I((24+offset-1)*(24+offset));
    return extend(sum,mag(term));
}

struct Local {
    Poly A; // h times the multiplier of U in dP/dw (regularized at the pole).
    Trig S; // sin(w) and its scaled Taylor coefficients.
};
struct Grid {
    int n,K;
    I step;
    std::vector<I> sine;
    std::vector<D> c;
    Grid(int count,const std::vector<double>& raw,double box):
        n(count),K(raw.size()-1),step(pi/I(2*count)),sine(8*count),c(K+1) {
        if(n<32 || K<2 || K>40) throw std::runtime_error("unsupported grid or bandwidth");
        for(int k=1;k<=K;k++) c[k]=D(center(raw[k],k<=2?box:0.),I(k==1),I(k==2));
        for(int i=0;i<8*n;i++) {
            int t=i;
            bool neg=t>=4*n;
            if(neg) t-=4*n;
            if(t>2*n) t=4*n-t;
            bool cosine=t>n;
            if(cosine) t=2*n-t;
            I v=sin_series(pi*I(t)/I(4*n),cosine);
            sine[i]=neg?-v:v;
        }
    }
    I sin_index(int index) const {
        int j=index%(8*n);
        return sine[j<0?j+8*n:j];
    }
    Local local(int sign,int index,bool span,bool pole,int multiple=1) const {
        I h=step*I(multiple);
        int j=2*index+(span?1:0);
        I radius=span?h/I(2):I(0);
        Poly r,r1,r2;
        Trig S,C,sinc;
        I s=extend(sin_index(j),radius.h);
        I co=extend(sin_index(j+2*n),radius.h);
        I weight(1);
        for(int l=0;l<=order+1;l++) {
            if(l<=order) { S[l]=s*weight; C[l]=co*weight; }
            if(l>0) sinc[l-1]=s*weight;
            I temp=s; s=co; co=-temp;
            weight=weight*h/I(l+1);
        }
        r[0]=D(I(1));
        for(int k=1;k<=K;k++) {
            int g=k*(2*n+sign*j);
            I v=extend(sin_index(g+2*n),(radius*I(k)).h);
            I d=extend(sin_index(g),(radius*I(k)).h);
            I b(1);
            for(int l=0;l<=order;l++) {
                D term=c[k]*b;
                r[l]=r[l]+term*v;
                r1[l]=r1[l]-term*(d*I(sign*k));
                r2[l]=r2[l]-term*(v*I(k*k));
                I temp=v; v=-d; d=temp;
                b=b*(h*I(sign*k))/I(l+1);
            }
        }
        Poly first=product(r2,S),second=product(r1,C),num;
        for(int i=0;i<=order;i++) num[i]=(first[i]-second[i])*(h*I(3));
        const auto& denominator_sine=pole?sinc:S;
        return {quotient(num,product(product(r,denominator_sine),denominator_sine)),S};
    }
};

struct State { D u,p; };
State initial(const Grid&grid,int sign,int start) {
    Local coeff=grid.local(sign,0,false,true,start);
    I h=grid.step*I(start);
    Poly ps,vs; ps[0]=D(I(1));
    for(int n=0;n<order;n++) {
        D x;
        for(int j=0;j<=n;j++) x=x+ps[n-j]*coeff.S[j+1];
        vs[n]=-x*h/I(n+2);
        D y;
        for(int j=0;j<=n;j++) y=y+coeff.A[j]*vs[n-j];
        ps[n+1]=y/I(n+1);
    }
    State st;
    for(int j=0;j<=order;j++) {
        st.p=st.p+ps[j];
        if(j+2<=order) st.u=st.u+vs[j];
    }
    I b1,b2,r0(1);
    for(int k=1;k<=grid.K;k++) {
        I ck=grid.c[k].x;
        double a=upper(mag(ck)+(k<=2?.011:0.));
        b1=b1+I(2)*I(k)*I(a);
        b2=b2+I(2)*I(k*k)*I(a);
        r0=r0+ck*grid.sin_index(k*2*grid.n+2*grid.n);
    }
    I rad(.01),minr=I(r0.l)-I(.022)-rad*b1;
    I contraction=I(.52)*rad*I(3)*(I(.0102)*b2+I(1.01)*b1)/minr;
    if(!(minr.l>0 && contraction.h<.8 && h.h<.009))
        throw std::runtime_error("analytic start bound failed");
    I M=I(1)/(I(1)-contraction),ratio=h/rad,tail=M/(I(1)-ratio);
    for(int j=0;j<=order;j++) tail=tail*ratio;
    I tail_u=tail*rad*rad*I(.51);
    st.p.x=extend(st.p.x,tail.h);
    st.u.x=extend(st.u.x,tail_u.h);
    double du=(I(101)*tail_u).h,dp=(I(101)*tail).h;
    st.u.p=extend(st.u.p,du); st.u.q=extend(st.u.q,du);
    st.p.p=extend(st.p.p,dp); st.p.q=extend(st.p.q,dp);
    return st;
}
State series_step(const Local&c,I h,State st,bool remainder) {
    Poly u,p; u[0]=st.u; p[0]=st.p; State value=st;
    for(int i=0;i<order;i++) {
        D a,b;
        for(int j=0;j<=i;j++) {
            a=a+p[i-j]*c.S[j];
            b=b+c.A[j]*u[i-j];
        }
        u[i+1]=-a*h/I(i+1); p[i+1]=b/I(i+1);
        if(i+1<order) { value.u=value.u+u[i+1]; value.p=value.p+p[i+1]; }
    }
    return remainder?State{u[order],p[order]}:value;
}
State entire_step(State st,const Local&c,I h) {
    I f=h*I(mag(c.S[0])),b(mag(c.A[0].x)),den=I(1)-f*b;
    if(den.l<=0) throw std::runtime_error("step contraction failed");
    auto bound=[&](I u,I p,I g) {
        I P=(I(mag(p))+g+b*I(mag(u)))/den,U=I(mag(u))+f*P;
        return std::pair<I,I>{extend(u,(f*P).h),extend(p,(g+b*U).h)};
    };
    auto base=bound(st.u.x,st.p.x,I(0));
    auto left=bound(st.u.p,st.p.p,I(mag(c.A[0].p))*I(mag(base.first)));
    auto right=bound(st.u.q,st.p.q,I(mag(c.A[0].q))*I(mag(base.first)));
    return {{base.first,left.first,right.first},{base.second,left.second,right.second}};
}
D branch(const Grid&grid,int sign) {
    int first=6;
    State state=initial(grid,sign,first);
    for(int k=first;k<grid.n;k++) {
        Local at=grid.local(sign,k,false,false);
        Local seg=grid.local(sign,k,true,false);
        State rem=series_step(seg,grid.step,entire_step(state,seg,grid.step),true);
        State mid=series_step(at,grid.step,state,false);
        state={mid.u+rem.u,mid.p+rem.p};
    }
    return state.u;
}
void show(int side,D value) {
    std::printf("%d F [%.17g %.17g] dc1 [%.17g %.17g] dc2 [%.17g %.17g]\n",
        side,value.x.l,value.x.h,value.p.l,value.p.h,value.q.l,value.q.h);
    std::fflush(stdout);
}
} // namespace

int main(int argc,char**argv) {
    int count=argc>1?std::atoi(argv[1]):3072;
    int K; if(!(std::cin>>K)) return 2;
    std::vector<double> c(K+1);
    for(int i=1;i<=K;i++) if(!(std::cin>>c[i])) return 2;
    const double radius=1e-8;
    Grid narrow(count,c,0),wide(count,c,radius);
    D central[]={branch(narrow,-1),branch(narrow,1)};
    D full[]={branch(wide,-1),branch(wide,1)};
    for(int i=0;i<2;i++) { show(2*i-1,central[i]); show(2*i-1,full[i]); }
    I B[2][2]={{I(-.05601866),I(-.87430280)},{I(-.27841573),I(.78968211)}};
    I deriv[2][2]={{full[0].p,full[0].q},{full[1].p,full[1].q}};
    I det=B[0][0]*B[1][1]-B[0][1]*B[1][0];
    if(det.l<=0 && det.h>=0) throw std::runtime_error("singular preconditioner");
    double contraction=0,shift=0;
    for(int i=0;i<2;i++) {
        shift=std::max(shift,mag(B[i][0]*central[0].x+B[i][1]*central[1].x));
        I total;
        for(int j=0;j<2;j++) total=total+I(mag(I(i==j)-B[i][0]*deriv[0][j]-B[i][1]*deriv[1][j]));
        contraction=std::max(contraction,total.h);
    }
    bool certified=contraction<1 && (I(shift)+I(contraction)*I(radius)).h<radius;
    std::printf("central shift %.17g contraction %.17g box %.17g certified %d\n",
         shift,contraction,radius,int(certified));
    return certified?0:1;
}
