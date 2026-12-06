// Directed existence enclosure for one complete signed-axis characteristic solution.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <iomanip>
#include <limits>
#include <stdexcept>
#include <vector>

struct I { double l,h; };
const double inf=std::numeric_limits<double>::infinity();
double dn(double x){return std::nextafter(x,-inf);}
double up(double x){return std::nextafter(x,inf);}
I pt(double x){return {x,x};}
I hull(I x,I y){return {std::min(x.l,y.l),std::max(x.h,y.h)};}
I operator+(I x,I y){return {dn(x.l+y.l),up(x.h+y.h)};}
I operator-(I x,I y){return {dn(x.l-y.h),up(x.h-y.l)};}
I operator-(I x){return {-x.h,-x.l};}
I operator*(I x,I y){
    std::array<double,4> v={x.l*y.l,x.l*y.h,x.h*y.l,x.h*y.h};
    return {dn(*std::min_element(v.begin(),v.end())),up(*std::max_element(v.begin(),v.end()))};
}
I operator/(I x,I y){if(y.l<=0 && y.h>=0)throw std::runtime_error("zero interval denominator");return x*I{dn(1/y.h),up(1/y.l)};}
I sq(I x){
    double a=x.l*x.l,b=x.h*x.h;
    return {x.l<=0&&x.h>=0?0:dn(std::min(a,b)),up(std::max(a,b))};
}
I frac(int i,int n){return pt(i)/pt(n);}
bool includes(I a,I b){return a.l<=b.l&&a.h>=b.h;}
double peak(I a){return std::max(std::abs(a.l),std::abs(a.h));}
I grow(I a,double extra){
    double d=up(.075*up(a.h-a.l)+extra);return {dn(a.l-d),up(a.h+d)};
}
using S=std::array<I,6>;
using E=std::array<I,3>;
S rhs(const S& z){
    auto [x,b,q,y,a,p]=z;
    I dom=pt(1)-a*b;
    if(dom.l<=0||peak(p)>30||peak(q)>30)throw std::runtime_error("characteristic chart guard");
    I k=pt(2)*(a+b)/(pt(1)+sq(x)+sq(y)),f=k*(y+a*x),g=k*(x+b*y);
    I common=p*q/dom;
    return {p,g*p,(a*g-f)*common,q,f*q,(b*f-g)*common};
}
int height(int i,int limit){
    long long x=i+1;
    if(x>=limit)return 0;
    long long n=1LL*limit*limit-x*x;
    int j=int(std::sqrt(double(n)));
    while(1LL*(j+1)*(j+1)<=n)++j;
    while(1LL*j*j>n)--j;
    return j;
}
int main(int argc,char**argv){
    if(argc!=6)throw std::runtime_error("axis table, grid reciprocal, grid outer radius index, sign-x, sign-y");
    int n=std::stoi(argv[2]),limit=std::stoi(argv[3]),sx=std::stoi(argv[4]),sy=std::stoi(argv[5]);
    const int cnt=limit+2;
    std::vector<std::array<double,4>> axis(4*cnt);
    std::ifstream input(argv[1],std::ios::binary);
    input.read(reinterpret_cast<char*>(axis.data()),axis.size()*sizeof(axis[0]));
    if(!input)throw std::runtime_error("axis enclosure file");
    auto edge=[&](int which,int site){
        auto w=axis[which*cnt+site];I polar={w[0],w[1]}, trace={w[2],w[3]};
        if(sx*sy<0){polar=-polar;trace=-trace;}
        return E{polar,trace,pt(1)};
    };
    I H=frac(1,n),span={0.,H.h},cut=frac(12,100),qt=frac(8352,10000);
    double dmin=100,omin=100,odot=100,kmax=0,mind=100,mx=0,my=0,mab=0,width=0;
    long long count=0,inside=0;
    std::vector<E> west(cnt),east(cnt);
    for(int j=0;j<cnt;++j)west[j]=edge(sy>0?2:3,j);
    int wi=-1,wj=-1;
    try{
      for(int i=0;i<limit;++i){
        E bottom=edge(sx>0?0:1,i);
        int ny=height(i,limit),ny_next=height(i+1,limit);
        for(int j=0;j<ny;++j){
            wi=i;wj=j;
            E left=west[j];
            I al=hull(frac(i,n),frac(i+1,n)),be=hull(frac(j,n),frac(j+1,n));
            S z,fr={};
            if(al.h<=cut.l && be.h<=cut.l){
                z={al,pt(0),pt(1),be,pt(0),pt(1)};
                east[j]={frac(i+1,n),pt(0),pt(1)};
                bottom={frac(j+1,n),pt(0),pt(1)};
            }else{
                S first={left[0],left[1],left[2],bottom[0],bottom[1],bottom[2]};
                bool closed=false;
                // Start from a uniform absolute derivative bound. Inflate only
                // when the box fails; once inward, intersect Picard images.
                for(double speed: {2.,4.,8.,16.,32.}){
                    const double pad=up(speed*H.h);
                    for(int k=0;k<6;++k)z[k]=first[k]+I{-pad,pad};
                    if((pt(1)-z[1]*z[4]).l<=0)continue;
                    fr=rhs(z);closed=true;
                    for(int k=0;k<6;++k)if(!includes(z[k],first[k]+span*fr[k]))closed=false;
                    if(closed)break;
                }
                if(!closed)throw std::runtime_error("uniform inward derivative box did not close");
                for(int pass=0;pass<3;++pass){
                    for(int k=0;k<6;++k)z[k]=first[k]+span*fr[k];
                    fr=rhs(z);
                }
                for(int k=0;k<3;++k){
                    east[j][k]=left[k]+H*fr[k];
                    bottom[k]=bottom[k]+H*fr[k+3];
                }
            }
            if(z[2].l<=0||z[5].l<=0)throw std::runtime_error("P or Q not positive");
            I dom=pt(1)-z[1]*z[4],jac=dom*z[2]*z[5],r2=sq(z[0])+sq(z[3]);
            if(dom.l<=0||jac.l<=0)throw std::runtime_error("Jacobian sign");
            mind=std::min({mind,z[2].l,z[5].l});dmin=std::min(dmin,jac.l);
            mab=std::max({mab,peak(z[1]),peak(z[4])});
            width=std::max({width,z[1].h-z[1].l,z[4].h-z[4].l});
            if(r2.l<=sq(qt).h){
                ++inside;
                I k0=pt(2)/sq(pt(1)+r2);
                I mean=k0*(z[1]+z[4])/dom;
                double upperK=up(peak(mean)+up(std::sqrt(up(up(peak(mean)*peak(mean))+up(peak(k0)*peak(k0))))));
                kmax=std::max(kmax,upperK);
            }
            if(j==ny-1||j>=ny_next){
                omin=std::min(omin,r2.l);
                odot=std::min(odot,(z[0]*al+z[3]*be).l);
            }
            mx=std::max(mx,peak(z[0]-al));my=std::max(my,peak(z[3]-be));++count;
        }
        west.swap(east);
      }
      bool whole=omin>sq(qt).h&&odot>0;
      std::cout<<std::setprecision(17)<<"CLOSED_LABEL_DOMAIN "<<n<<" "<<limit<<" "<<sx<<" "<<sy
               <<" cells "<<count<<" inside "<<inside<<" jac "<<dmin<<" P_Q "<<mind<<" rim_sq "<<omin
               <<" boundary_dot "<<odot<<" curvature "<<kmax<<" largest_AB "<<mab<<" widest_AB "<<width
               <<" coord "<<mx<<" "<<my<<" target_covered "<<whole<<"\n";
      return whole?0:3;
    }catch(const std::exception& e){
      std::cout<<"SPLIT_REQUIRED "<<n<<" "<<limit<<" "<<sx<<" "<<sy<<" ij "<<wi<<" "<<wj<<" cells "<<count
               <<" max_AB "<<mab<<" widest "<<width<<" jac "<<dmin<<" reason "<<e.what()<<"\n";
      return 2;
    }
}
