#include <gmpxx.h>
#include <array>
#include <cmath>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using Q = mpq_class;
using Jet = std::array<Q,3>;
Q dyadic() {
    std::string s;
    if (!(std::cin >> s)) throw std::runtime_error("short input");
    char *end = nullptr; double d = std::strtod(s.c_str(), &end);
    if (*end || !std::isfinite(d)) throw std::runtime_error("invalid finite dyadic");
    return Q(d);
}
Jet cubic(const std::vector<Q>& x, const std::vector<Q>& y, const Q& v) {
    const int n = x.size();
    std::vector<Q> h(n-1), sec(n-1), c(n), d(n);
    for(int i=0;i<n-1;i++){
        h[i]=x[i+1]-x[i];
        if(h[i]<=0)throw std::runtime_error("non-increasing knots");
        sec[i]=(y[i+1]-y[i])/h[i];
    }
    for(int i=0;i<n;i++) if(y[i]<=Q(84,1000)) throw std::runtime_error("raw radius node lower bound");
    for(auto &v:h) if(v>=Q(2,1000)) throw std::runtime_error("raw radius interval width");
    for(int i=0;i<n;i++){
        Q diag, rhs, above=0;
        if(i==0){diag=2*h[0];above=h[0];rhs=6*sec[0];}
        else if(i==n-1){diag=2*h[i-1];rhs=6*(-1-sec[i-1]);}
        else{diag=2*(h[i-1]+h[i]);above=h[i];rhs=6*(sec[i]-sec[i-1]);}
        Q gap=diag-above-(i?h[i-1]:Q(0));
        if(abs(rhs)>=11*gap) throw std::runtime_error("raw clamped second derivative bound");
        if(i){diag-=h[i-1]*c[i-1];rhs-=h[i-1]*d[i-1];}
        if(diag<=0)throw std::runtime_error("nonpositive clamped spline pivot");
        c[i]=above/diag;d[i]=rhs/diag;
    }
    int j=0;while(j+1<n-1 && x[j+1]<=v) ++j;
    Q next=d[n-1];
    for(int i=n-2;i>j;i--)next=d[i]-c[i]*next;
    Q m=d[j]-c[j]*next, alpha=(x[j+1]-v)/h[j], b=(v-x[j])/h[j];
    return {alpha*y[j]+b*y[j+1]+h[j]*h[j]*((alpha*alpha*alpha-alpha)*m+(b*b*b-b)*next)/6,
        sec[j]+h[j]*((1-3*alpha*alpha)*m+(3*b*b-1)*next)/6, alpha*m+b*next};
}
Jet bspline(const std::vector<Q>& t,const std::vector<Q>& weights,const Q& x) {
    std::vector<Jet> b(t.size());
    for(unsigned i=0;i+1<t.size();i++)b[i]={Q(t[i]<=x && x<t[i+1]),0,0};
    for(unsigned k=1;k<=3;k++){
        for(unsigned i=0;i+k+1<t.size();i++){
            Q da=t[i+k]-t[i],db=t[i+k+1]-t[i+1];
            Jet value={0,0,0};
            if(da>0) for(int j=0;j<3;j++) value[j]+=((x-t[i])*b[i][j]+(j?j*b[i][j-1]:Q(0)))/da;
            if(db>0) for(int j=0;j<3;j++) value[j]+=((t[i+k+1]-x)*b[i+1][j]-(j?j*b[i+1][j-1]:Q(0)))/db;
            b[i]=value;
        }
    }
    Jet res={0,0,0};for(unsigned i=0;i<weights.size();i++)for(int j=0;j<3;j++)res[j]+=weights[i]*b[i][j];
    return res;
}
int main(){
    const Q a=dyadic(),b=dyadic(),r0=dyadic(),h=(b-a)/14;int n;std::cin>>n;if(n!=1001)throw std::runtime_error("bad radial knots");
    std::vector<Q>x(n),y(n);for(int i=0;i<n;i++){x[i]=dyadic();y[i]=dyadic();}
    int k;std::cin>>k;if(k!=13)throw std::runtime_error("bad control knots");
    std::vector<Q> cut(k);for(auto& t:cut)t=dyadic();
    std::vector<Q> knots(3,cut.front());knots.insert(knots.end(),cut.begin(),cut.end());knots.insert(knots.end(),3,cut.back());
    std::vector<Q> w(15);for(int i=3;i<=11;i++)w[i]=dyadic();
    if(a<=0 || b<=a || b>=Q(451,1000) || r0<=Q(85,100)) throw std::runtime_error("inlet range");
    for(auto &v:w) if(abs(v)>=Q(19,1000)) throw std::runtime_error("outer B-spline bound");
    Jet left={r0*(1+a*a*a*a/2),2*r0*a*a*a,6*r0*a*a},right=cubic(x,y,b),extra=bspline(knots,w,b);
    for(int j=0;j<3;j++)right[j]+=extra[j];
    std::vector<Q> ac(15),v0(15),v1(15);ac[0]=left[2];ac[14]=right[2];
    Q m0=right[1]-left[1],m1=right[0]-left[0]-(b-a)*left[1];
    for(int i=0;i<=14;i++){
        v0[i]=(i==0||i==14)?h/2:h;v1[i]=h*(b-a-h*i);
        if(i==0)v1[i]=h*(b-a)/2-h*h/6;if(i==14)v1[i]=h*h/6;
        if(i==3||i==11)continue;
        if(i>0&&i<14)ac[i]=dyadic();
        m0-=v0[i]*ac[i];m1-=v1[i]*ac[i];
    }
    Q det=v0[3]*v1[11]-v0[11]*v1[3];
    ac[3]=(m0*v1[11]-v0[11]*m1)/det;ac[11]=(v0[3]*m1-m0*v1[3])/det;
    for(auto &v:ac) if(abs(v)>=2) throw std::runtime_error("new radius acceleration bound");
    Q p=left[0],z=left[1];for(int i=0;i<14;i++){p+=h*z+h*h*(2*ac[i]+ac[i+1])/6;z+=h*(ac[i]+ac[i+1])/2;}
    if(p!=right[0]||z!=right[1]||ac[14]!=right[2])throw std::runtime_error("right endpoint mismatch");
    std::cout<<std::setprecision(17)<<"complete 1001-knot clamped spline and nine B-spline controls. Exact rational seam residuals 0 0 0.\n";
    std::cout<<"left ";for(auto&q:left) std::cout<<q.get_d()<<" ";std::cout<<"\nright ";for(auto&q:right)std::cout<<q.get_d()<<" ";
    std::cout<<"\nacceleration 3,11 "<<ac[3].get_d()<<" "<<ac[11].get_d()<<"\nright rational bit sizes ";
    for(auto&q:right)std::cout<<mpz_sizeinbase(q.get_num_mpz_t(),2)<<"/"<<mpz_sizeinbase(q.get_den_mpz_t(),2)<<" ";
    std::cout<<"\npositive entire radius: all nodal y > .084, h < .002, raw |M| < 11; extra < .019, inlet |acceleration| < 2.\n";
}
