// New physical rolling radius 1.003, zero core shift and a smooth flat section at both mirror cuts.
#define main preceding_paired_conductivity_main
#include "paired.cpp"
#undef main
struct TwoBounds { I density,conductivity; };
TwoBounds actual_bounds(I v,I az,I k){
    const I R=rational(1003,1000),rho0=rational(1012,1000),amp{4830116958467LL,4830116958468LL};
    I st=root(nonnegative(one-sq(v))),ca=root(nonnegative(one-sq(az))),pow=p768(v);
    I rho=rho0+amp*pow,x=rho0*v+amp*v*pow*rational(1,769);
    Even h(R*k*v/(one+k*x)),b(R/rho),p(zero,ca*v,zero),g(one,rational(2,1)*st*az*v,zero);
    Even det=g-p*p,rtd=roots(det),U=roots(Even(one,zero,-one))*reciprocal(det*rtd);
    Even l=Even(one)+h*(U*g-Even(one)),m=-b*U*p,n=-h*U*p,o=Even(one)+b*(U-Even(one));
    Even j=rtd*(l*o-n*m),di=reciprocal(j);
    Even s11=l*l+p*l*n+p*l*n+g*n*n,s22=m*m+p*m*o+p*m*o+g*o*o,s12=l*m+p*(l*o+n*m)+g*n*o;
    I h11=(s22*di).e,h22=(s11*di).e,h12=(-s12*di).e;
    return {j.e,half(h11+h22)+root(sq(half(h11-h22))+sq(h12))};
}
int main(){
    q2={0,rational(48*48,1000*1000).h};
    std::array<I,3> full{{{-S,S},{0,S},{-rational(25,1000).h,rational(1000,2148).h}}};
    struct Work{std::array<I,3> b;int depth;};
    std::vector<Work> stack{{full,0}};I64 good=0,unresolved=0,seen=0,maxC=0,minA=0,maxA=0;int deep=0;
    while(!stack.empty()){
        auto top=stack.back();stack.pop_back();++seen;deep=std::max(deep,top.depth);
        try{
            auto z=actual_bounds(top.b[0],top.b[1],top.b[2]);
            if(z.conductivity.h<=rational(275,100).l && z.density.l>=-3*S && z.density.h<=3*S){
                ++good;maxC=std::max(maxC,z.conductivity.h);minA=std::min(minA,z.density.l);maxA=std::max(maxA,z.density.h);continue;
            }
        }catch(const std::domain_error&){}catch(const std::overflow_error&){}
        if(top.depth>=55||seen>=26000000){++unresolved;continue;}
        auto size=[&](int j){I a=top.b[j];double x=double(a.l)/S,y=double(a.h)/S;
            if(j==2)return 3*(y-x);
            return std::acos(std::clamp(x,-1.,1.))-std::acos(std::clamp(y,-1.,1.));};
        int i=0;for(int j=1;j<3;++j)if(size(j)>size(i))i=j;
        I b=top.b[i];I64 m=b.l+(b.h-b.l)/2;
        if(m==b.l||m==b.h){++unresolved;continue;}
        ++top.depth;auto next=top;top.b[i].h=m;next.b[i].l=m;stack.push_back(top);stack.push_back(next);
    }
    std::cout<<"REAL_SLEEVE_ALL_TANGENTS "<<good<<" "<<unresolved<<" "<<seen<<" "<<deep<<" "<<minA<<" "<<maxA<<" "<<maxC<<" / "<<S<<"\n";
    std::ofstream out("real-straight-period-control.json");
    out<<"{\"dyadic_unit\":"<<S<<",\"passed\":"<<good<<",\"unresolved\":"<<unresolved<<",\"visited\":"<<seen<<",\"max_depth\":"<<deep<<",\"lower_area_coefficient\":"<<minA<<",\"upper_area_coefficient\":"<<maxA<<",\"upper_conductivity_coefficient\":"<<maxC<<"}\n";
    return unresolved?2:0;
}
