// Directed first jets on geometric cube faces. The Gaussian is bounded by an
// outward Taylor polynomial on a small interval followed by exact squaring counts.
#include <algorithm>
#include <array>
#include <cmath>
#include <cfenv>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>
using std::array;
using std::vector;

double down(double x){return std::nextafter(x,-std::numeric_limits<double>::infinity());}
double up(double x){return std::nextafter(x,std::numeric_limits<double>::infinity());}
struct I {
    double l,h;
    I(double x=0):l(x),h(x){}
    I(double a,double b):l(a),h(b){}
};
I operator+(I x,I y){return I(down(x.l+y.l),up(x.h+y.h));}
I operator-(I x){return I(-x.h,-x.l);}
I operator-(I x,I y){return x+(-y);}
I operator*(I x,I y){
    double a=x.l*y.l,b=x.l*y.h,c=x.h*y.l,d=x.h*y.h;
    return I(down(std::min({a,b,c,d})),up(std::max({a,b,c,d})));
}
I inv(I x){
    if(x.l<=0 && x.h>=0)throw std::domain_error("zero denominator");
    return I(down(1/x.h),up(1/x.l));
}
I operator/(I x,I y){return x*inv(y);}
I sq(I x){
    double a=x.l*x.l,b=x.h*x.h;
    return I(x.l<=0 && x.h>=0?0:down(std::min(a,b)),up(std::max(a,b)));
}
I root(I x){
    if(!(x.l>0))throw std::domain_error("nonpositive square root lower bound");
    return I(down(std::sqrt(x.l)),up(std::sqrt(x.h)));
}
I exponential(double d){
    if(d>1e-10 || d< -500 || !std::isfinite(d))throw std::domain_error("exponential domain");
    int k=0;while(std::abs(d)>.125){d*=.5;++k;}
    I p(1),term(1);
    for(int i=1;i<=14;++i){term=term*I(d)/I(i);p=p+term;}
    // e^(.125)*(.125)^15/15! < 3e-26.
    p=p+I(-3e-26,3e-26);
    for(int i=0;i<k;++i)p=sq(p);
    return p;
}
I ex(I x){return I(exponential(x.l).l,exponential(std::min(x.h,0.)).h);}

#if defined(R940_RAY_TIME_JET)
#include "r940_spherical_time_slopes_and_their_two_angular_derivatives.hpp"
#elif defined(R940_CENTERED_SECOND_JET)
#include "r940_centered_angular_second_derivatives_for_the_geometric_ray_cover.hpp"
#else
struct J {
    I p,u,v;
    J(double x=0):p(x),u(0),v(0){}
    J(I x):p(x),u(0),v(0){}
    J(I x,I a,I b):p(x),u(a),v(b){}
};
J operator+(J x,J y){return J(x.p+y.p,x.u+y.u,x.v+y.v);}
J operator-(J x){return J(-x.p,-x.u,-x.v);}
J operator-(J x,J y){return x+(-y);}
J operator*(J x,J y){return J(x.p*y.p,x.u*y.p+x.p*y.u,x.v*y.p+x.p*y.v);}
J inverse(J x){I y=inv(x.p),d=-sq(y);return J(y,d*x.u,d*x.v);}
J operator/(J x,J y){return x*inverse(y);}
J square(J x){I f=I(2)*x.p;return J(sq(x.p),f*x.u,f*x.v);}
J square_root(J x){I y=root(x.p),d=I(.5)/y;return J(y,d*x.u,d*x.v);}
J expneg(J x){I y=ex(x.p);return J(y,y*x.u,y*x.v);}
#endif
template<class T>using V=array<T,3>;
template<class T>V<T> plus(V<T> x,V<T> y){for(int k=0;k<3;k++)x[k]=x[k]+y[k];return x;}
template<class T>V<T> minusv(V<T> x,V<T> y){for(int k=0;k<3;k++)x[k]=x[k]-y[k];return x;}
template<class T>V<T> times(V<T> x,T a){for(auto &z:x)z=z*a;return x;}
template<class T>T dot(V<T> x,V<T> y){return x[0]*y[0]+x[1]*y[1]+x[2]*y[2];}
template<class T>V<T> cross(V<T> x,V<T> y){return {x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]};}
J norm2(V<J> x){return square(x[0])+square(x[1])+square(x[2]);}
V<J> normalized(V<J> x){return times(x,inverse(square_root(norm2(x))));}
V<I> components(V<J> v,int i){return {i==0?v[0].p:i==1?v[0].u:v[0].v,i==0?v[1].p:i==1?v[1].u:v[1].v,i==0?v[2].p:i==1?v[2].u:v[2].v};}
struct Basis{V<J> a;J c;int degree;};
struct G{V<J> c,v;};
struct Layer{J s,q,invvar;vector<G> fields;};
struct Data{J s,q;I r;vector<Basis> terms;vector<Layer> layers;};
struct Box{int face,level,u,v;};

std::pair<V<J>,V<J>> position_normal(const Data& d,const Box& box,bool point){
    int m=1<<box.level;double a=2.*box.u/m-1,b=2.*box.v/m-1,h=2./m;
    #ifdef R940_CENTERED_SECOND_JET
    coordinate_radius=point?0.:h/2;
    #endif
    I U=point?I(a+h/2):I(a,a+h),V0=point?I(b+h/2):I(b,b+h);
    int perm=box.face/2,sg=box.face%2?1:-1;
    V<J> n;n[perm]=J(sg);n[(perm+1)%3]=J(U,1,0);n[(perm+2)%3]=J(V0,0,1);n=normalized(n);
    V<J> grad{};J u;
    for(const auto& b:d.terms){
        J t=dot(n,b.a),pp(1),dp(0);
        if(b.degree>0){
            J pv(1),dv(0);pp=t;dp=J(1);
            for(int k=1;k<b.degree;++k){
                J np=(J(2*k+1)*t*pp-J(k)*pv)/J(k+1);
                J nd=(J(2*k+1)*(pp+t*dp)-J(k)*dv)/J(k+1);
                pv=pp;pp=np;dv=dp;dp=nd;
            }
        }
        u=u+b.c*pp;grad=plus(grad,times(b.a,b.c*dp));
    }
    V<J> slope=times(minusv(grad,times(n,dot(grad,n))),inverse(u));
    V<J> N=times(plus(n,slope),inverse(square_root(J(1)+norm2(slope))));
    V<J> X=plus(times(n,d.s/u),times(N,d.q));
    for(auto& L:d.layers){
        V<J> Y=X;array<V<J>,3> cols{};

        for(auto& g:L.fields){
            V<J> delta=minusv(X,g.c);J w=expneg(-J(.5)*L.invvar*norm2(delta));Y=plus(Y,times(g.v,w));
            for(int j=0;j<3;++j)cols[j]=minusv(cols[j],times(g.v,w*L.invvar*delta[j]));
        }
        // cof(I+A) = (1+tr A) I - A^T + cof A. Keeping the perturbation
        // separate avoids repeatedly enclosing the exact identity |N|^2=1.
        V<J> z{};for(int j=0;j<3;++j){
            z=plus(z,times(cross(cols[(j+1)%3],cols[(j+2)%3]),N[j]));
            z[j]=z[j]-dot(cols[j],N);
        }
        J trace=cols[0][0]+cols[1][1]+cols[2][2],factor=J(1)+trace;
        if(factor.p.l>0)z=times(z,inverse(factor));else z=plus(z,times(N,trace));
        N=times(plus(N,z),inverse(square_root(J(1)+J(2)*dot(N,z)+norm2(z))));
        X=times(plus(Y,times(N,L.q)),L.s);
    }
    return {X,N};
}
array<I,6> evaluate(const Data& d,const Box& box,bool point=false){
    int sg=box.face%2?1:-1;
    auto [X,N]=position_normal(d,box,point);
    V<I> x=components(X,0),nn=components(N,0),du=components(X,1),dv=components(X,2),nu=components(N,1),nv=components(N,2);
    array<I,6> hbox;hbox[0]=dot(x,nn)-d.r;hbox[5]=I(sg)*dot(nn,cross(du,dv));
    for(int j=0;j<2;++j){
        I s=I(j?1:-1)*d.r;
        V<I> a=plus(du,times(nu,s)),b=plus(dv,times(nv,s));
        hbox[1+2*j]=I(sg)*dot(nn,cross(a,b));hbox[2+2*j]=dot(du,a);
    }
    return hbox;
}
I readi(std::istream& in){double a,b;in>>a>>b;if(!in || a>b)throw std::runtime_error("invalid interval");return I(a,b);}
V<J> readv(std::istream& in){return {J(readi(in)),J(readi(in)),J(readi(in))};}
#ifndef R940_RAY_NO_MAIN
int main(int argc,char** argv){
    if(argc!=5 || !std::numeric_limits<double>::is_iec559 || std::fegetround()!=FE_TONEAREST)return 2;
    std::ifstream in(argv[1]);std::ofstream out(argv[2]);int start=std::stoi(argv[3]),depth=std::stoi(argv[4]);
    Data d;d.r=readi(in);d.s=J(readi(in));d.q=J(readi(in));int n;in>>n;
    for(int k=0;k<n;++k){int g;in>>g;auto c=readi(in);auto a=readv(in);d.terms.push_back({a,J(c),g});}
    int stages;in>>stages;for(int i=0;i<stages;++i){
        Layer L;L.s=J(readi(in));L.q=J(readi(in));L.invvar=J(inv(readi(in)));int k;in>>k;
        for(int j=0;j<k;++j){auto c=readv(in),v=readv(in);L.fields.push_back({c,v});}
        d.layers.push_back(L);
    }
    vector<Box> boxes;int z=1<<start;
    for(int f=0;f<6;++f)for(int a=0;a<z;++a)for(int b=0;b<z;++b)boxes.push_back({f,start,a,b});
    std::cout<<std::setprecision(16);long long seen=0,passed=0;
    for(int l=start;l<=depth&&!boxes.empty();++l){
        vector<Box> bad;long long local=0;array<double,6> best={1e100,1e100,1e100,1e100,1e100,1e100};
        for(const auto& b:boxes){
            ++seen;bool ok=true;
            try{
                auto h=evaluate(d,b);for(int i=0;i<6;++i)ok=ok && h[i].l>0;
                if(ok){++passed;++local;for(int i=0;i<6;++i)best[i]=std::min(best[i],h[i].l);}
            }catch(const std::domain_error&){ok=false;}
            if(!ok){
                if(seen%97==0){
                    try{
                        auto h=evaluate(d,b,true);
                        for(int i=0;i<6;++i)if(h[i].h<0){
                            std::cout<<"DIRECTED FAILED POINT "<<b.face<<" "<<b.level<<" "<<b.u<<" "<<b.v<<" inequality "<<i<<" upper "<<h[i].h<<std::endl;
                            return 3;
                        }
                    }catch(const std::domain_error&){}
                }
                bad.push_back(b);
            }
        }
        std::cout<<"DIRECTED CUBE LEVEL "<<l<<" addresses "<<boxes.size()<<" passed "<<local<<" unresolved "<<bad.size()<<std::endl;
        boxes.clear();
        if(l==depth){for(const auto& b:bad)out<<b.face<<" "<<b.level<<" "<<b.u<<" "<<b.v<<"\n";break;}
        for(const auto& b:bad)for(int a=0;a<2;++a)for(int c=0;c<2;++c)boxes.push_back({b.face,b.level+1,2*b.u+a,2*b.v+c});
    }
    std::cout<<"DIRECTED CHECKED CELLS "<<seen<<" CERTIFIED LEAVES "<<passed<<std::endl;
}
#endif
