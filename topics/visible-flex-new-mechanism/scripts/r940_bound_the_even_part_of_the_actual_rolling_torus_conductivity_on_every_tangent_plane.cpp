// Exact outward dyadic arithmetic for the paired physical shear on the rolled torus.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using I64 = std::int64_t;
using Wide = __int128_t;
constexpr I64 S = I64(1) << 36;
struct I { I64 l,h; };
const I zero{0,0}, one{S,S};
I64 floor_ratio(Wide x, Wide y) {
    if(y<=0) throw std::logic_error("nonpositive denominator");
    Wide a=x/y-(x<0 && x%y!=0);
    if(a<=-(Wide(1)<<60)||a>=(Wide(1)<<60))throw std::overflow_error("dyadic is too wide");
    return static_cast<I64>(a);
}
I rational(I64 n,I64 d){return {floor_ratio(Wide(n)*S,d),-floor_ratio(-Wide(n)*S,d)};}
I operator+(I x,I y){return {x.l+y.l,x.h+y.h};}
I operator-(I x){return {-x.h,-x.l};}
I operator-(I x,I y){return x+-y;}
I operator*(I x,I y){
    const std::array<Wide,4> p{Wide(x.l)*y.l,Wide(x.l)*y.h,Wide(x.h)*y.l,Wide(x.h)*y.h};
    auto e=std::minmax_element(p.begin(),p.end());
    return {floor_ratio(*e.first,S),-floor_ratio(-*e.second,S)};
}
I inv(I x){if(x.l<=0)throw std::domain_error("nonpositive interval divisor");return {floor_ratio(Wide(S)*S,x.h),-floor_ratio(-Wide(S)*S,x.l)};}
I operator/(I x,I y){return x*inv(y);}
I sq(I x){
    auto absmax=std::max(std::abs(x.l),std::abs(x.h));
    auto absmin=x.l<=0 && x.h>=0?I64(0):std::min(std::abs(x.l),std::abs(x.h));
    return {floor_ratio(Wide(absmin)*absmin,S),-floor_ratio(-Wide(absmax)*absmax,S)};
}
I64 root_floor(Wide k){
    if(k<0)throw std::domain_error("negative radicand");
    I64 a=static_cast<I64>(sqrtl(static_cast<long double>(k)));
    while(Wide(a)*a>k)--a;
    while(Wide(a+1)*(a+1)<=k)++a;
    return a;
}
I root(I x){
    if(x.l<0)throw std::domain_error("negative root box");
    I64 l=root_floor(Wide(x.l)*S),h=root_floor(Wide(x.h)*S);
    return {l,h+(Wide(h)*h<Wide(x.h)*S)};
}
I p768(I x){
    I z=sq(x);
    for(int i=0;i<7;++i)z=sq(z);  // x^256
    return z*sq(z);
}
I half(I x){return {floor_ratio(x.l,2),-floor_ratio(-Wide(x.h),2)};}
I nonnegative(I x){return {std::max<I64>(0,x.l),std::max<I64>(0,x.h)};}

// f(+q)=b+q o+q^2 e, f(-q)=b-q o+q^2 e. No division by q occurs.
struct Even{
    I b,o,e;
    Even(I base):b(base),o(zero),e(zero){}
    Even(I B,I O,I E):b(B),o(O),e(E){}
};
I q2;
Even operator+(Even x,Even y){return {x.b+y.b,x.o+y.o,x.e+y.e};}
Even operator-(Even x){return {-x.b,-x.o,-x.e};}
Even operator-(Even x,Even y){return x+-y;}
Even operator*(Even x,Even y){
    return {x.b*y.b,(x.b+q2*x.e)*y.o+(y.b+q2*y.e)*x.o,x.b*y.e+x.e*y.b+q2*x.e*y.e+x.o*y.o};
}
Even reciprocal(Even x){
    I mean=x.b+q2*x.e;I pair=sq(mean)-q2*sq(x.o);
    return {inv(x.b),-x.o/pair,(sq(x.o)-x.b*x.e-q2*sq(x.e))/(x.b*pair)};
}
Even roots(Even x){
    I b=root(x.b),mean=x.b+q2*x.e,prodroot=root(sq(mean)-q2*sq(x.o));
    I evenmean=root(half(mean+prodroot));
    I div=(x.b*x.e+x.b*x.e+q2*sq(x.e)-sq(x.o))/(prodroot+x.b);
    return {b,half(x.o/evenmean),half((x.e+div)/(evenmean+b))};
}

using Box=std::array<I,4>; // cos(theta), |sin(azimuth)|, signed planar curvature, core shift
I bound(const Box& box){
    I v=box[0], az=box[1], k=box[2];
    I st=root(nonnegative(one-sq(v))),ca=root(nonnegative(one-sq(az)));
    const I R=rational(994,1000),rho0=rational(1012,1000),amp{4830116958467LL,4830116958468LL};
    const I a=box[3];
    I pow=p768(v),rho=rho0+amp*pow,x=rho0*v+amp*v*pow*rational(1,769);
    Even h(R*k*v/(one+k*(a+x))),b(R/rho);
    Even p(zero,ca*v,zero),g(one,rational(2,1)*st*az*v,zero);
    Even det=g-p*p;
    Even U=roots(Even(one,zero,-one))*reciprocal(det*roots(det));
    Even l=Even(one)+h*(U*g-Even(one)),m=-b*U*p,n=-h*U*p,o=Even(one)+b*(U-Even(one));
    Even s11=l*l+p*l*n+p*l*n+g*n*n,s22=m*m+p*m*o+p*m*o+g*o*o;
    Even s12=l*m+p*(l*o+n*m)+g*n*o;
    Even den=reciprocal(roots(det)*(l*o-n*m));
    I h11=(s22*den).e,h22=(s11*den).e,h12=(-s12*den).e;
    return half(h11+h22)+root(sq(half(h11-h22))+sq(h12));
}
int main(){
    q2={0,rational(5625LL*5625,100000LL*100000).h};
    I target=rational(265,100);
    Box initial{{{-S,S},{0,S},{-rational(25,1000).h,rational(1000,2148).h},{-rational(15,1000).h,rational(15,1000).h}}};
    struct Node{Box b;int depth;};
    std::vector<Node> stack{{initial,0}};
    I64 worst=0,passed=0,unknown=0,visited=0;int maxdepth=0;
    while(!stack.empty()){
        Node top=stack.back();stack.pop_back();++visited;
        maxdepth=std::max(maxdepth,top.depth);I64 hi=I64(1)<<58;
        try{hi=bound(top.b).h;}catch(const std::domain_error&){}catch(const std::overflow_error&){}
        if(hi<=target.l){worst=std::max(worst,hi);++passed;continue;}
        if(top.depth>=56 || visited>24000000){++unknown;continue;}
        // The meridian peak is narrow in cos(theta), so compare angular uncertainty by a sqrt metric near +/-1.
        auto width=[&](int i){
            const auto [l,h]=top.b[i];
            double a=static_cast<double>(l)/S,b=static_cast<double>(h)/S;
            if(i<=1)return std::acos(std::clamp(a,-1.,1.))-std::acos(std::clamp(b,-1.,1.));
            return 3*(b-a);
        };
        int cut=0;for(int i=1;i<4;++i)if(width(i)>width(cut))cut=i;
        I iv=top.b[cut];I64 mid=iv.l+(iv.h-iv.l)/2;
        if(mid==iv.l||mid==iv.h){++unknown;continue;}
        Node right=top;++right.depth;right.b[cut].l=mid;stack.push_back(right);
        ++top.depth;top.b[cut].h=mid;stack.push_back(top);
    }
    std::ofstream out("paired-conductivity-integer-result.json");
    out<<"{\"denominator\":"<<S<<",\"accepted\":"<<passed<<",\"unresolved\":"<<unknown<<",\"visited\":"<<visited<<",\"max_depth\":"<<maxdepth<<",\"maximum_upper_numerator\":"<<worst<<",\"target\":2.65}\n";
    std::cout<<"DIRECTED_PAIRED_PHYSICAL_CONDUCTIVITY "<<passed<<" "<<unknown<<" "<<visited<<" "<<maxdepth<<" "<<worst<<"/"<<S<<"\n";
    return unknown?2:0;
}
