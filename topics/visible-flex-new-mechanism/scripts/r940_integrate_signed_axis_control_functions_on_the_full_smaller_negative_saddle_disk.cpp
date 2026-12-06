// Semilinear Goursat integration in real characteristic labels.
// The original signed-rectangle evolution is retained. This input preserves
// a full natural square and reads four independent finite-width axis traces.
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using State = std::array<double,6>; // X, B, Q, Y, A, P
struct Metric {
    double q,w,amp,h;
    std::vector<std::array<double,2>> sigma;
    Metric(double q0,double w0,double a):q(q0),w(w0),amp(a),h(w/4096.) {
        sigma.push_back({std::log1p(q*q),2*q/(1+q*q)});
        // The coarsest signed axis includes its full rectangle, halo and RK stages.
        for (int i=0;i<65536;++i) {
            double r=q+i*h;
            auto v=sigma.back();
            auto step=[&](double d,double p,double z) {
                double C=2*std::exp(-amp*smooth((d-q)/w)[0]);
                return std::array<double,2>{z,C*C*std::exp(-2*p)-z/d};
            };
            auto k1=step(r,v[0],v[1]);
            auto k2=step(r+h/2,v[0]+h*k1[0]/2,v[1]+h*k1[1]/2);
            auto k3=step(r+h/2,v[0]+h*k2[0]/2,v[1]+h*k2[1]/2);
            auto k4=step(r+h,v[0]+h*k3[0],v[1]+h*k3[1]);
            for(int k=0;k<2;++k)v[k]+=h*(k1[k]+2*k2[k]+2*k3[k]+k4[k])/6;
            sigma.push_back(v);
        }
    }
    static std::array<double,2> smooth(double t) {
        if(t<=0)return {0.,0.};
        if(t>=1)return {1.,0.};
        double logit=1/(1-t)-1/t;
        double ex=std::exp(-std::abs(logit));
        double S=logit>=0?1/(1+ex):ex/(1+ex);
        double d=(ex/((1+ex)*(1+ex)))*(1/(t*t)+1/((1-t)*(1-t)));
        return {S,d};
    }
    std::array<double,2> get(double r) const {
        if(amp==0. || r<=q)return {std::log1p(r*r),2*r/(1+r*r)};
        double t=(r-q)/h;
        int k=int(t);
        if(k+1>=int(sigma.size()))throw std::runtime_error("radial metric table extent at r="+std::to_string(r)+", maximum="+std::to_string(q+h*(sigma.size()-1)));
        return {(1-t+k)*sigma[k][0]+(t-k)*sigma[k+1][0],
                (1-t+k)*sigma[k][1]+(t-k)*sigma[k+1][1]};
    }
};

State base(double a,double b) {return {a,0.,1.,b,0.,1.};}
State rhs(const State &v,const Metric &metric) {
    const double X=v[0],B=v[1],Q=v[2],Y=v[3],A=v[4],P=v[5];
    const double r=std::hypot(X,Y);
    if(r==0)return {P,0.,0.,Q,0.,0.};
    auto sig=metric.get(r);
    double cr=-metric.amp*metric.smooth((r-metric.q)/metric.w)[1]/metric.w;
    double F=(A+B)*sig[1]*(Y+A*X)/r+.5*(1-A*B)*cr*(X-A*Y)/r;
    double G=(A+B)*sig[1]*(X+B*Y)/r+.5*(1-A*B)*cr*(Y-B*X)/r;
    return {P,G*P,(A*G-F)*P*Q/(1-A*B),Q,F*Q,(B*F-G)*P*Q/(1-A*B)};
}

int main(int argc,char **argv) {
    if(argc!=11)throw std::runtime_error("prefix, square, width, trace amplitude, level, quadrant signs, trace rise, cover radius");
    std::string path=argv[1];
    double q=std::stod(argv[2]),w=std::stod(argv[3]),unused_legacy_trace=std::stod(argv[4]);
    (void)unused_legacy_trace;
    int n=std::stoi(argv[5]);
    double R=q+w,h=R/n,cover=std::stod(argv[9])+4*h;
    int sx=std::stoi(argv[6]),sy=std::stoi(argv[7]);
    int cap=int(std::ceil(cover/h))+3;
    Metric metric(q,w,0.);
    std::ofstream data(path+".bin",std::ios::binary);
    std::ofstream meta(path+".rows");
    std::ofstream prof(path+".metric");
    prof<<std::setprecision(17);
    for(int j=0;j<=4096;++j)prof<<q+j*metric.h<<" "<<metric.sigma[j][0]<<" "<<metric.sigma[j][1]<<"\n";
    std::vector<State> last(cap+5),cur(cap+5),dl(cap+5),dc(cap+5);
    std::ifstream input(argv[10]);
    int count;
    if(!(input>>count) || count<=0) throw std::runtime_error("axis profile table");
    std::vector<std::array<double,6>> modes(count);
    for(auto &row:modes) for(auto &item:row) {
        if(!(input>>item)||!std::isfinite(item)) throw std::runtime_error("nonfinite axis profile");
    }
    for(const auto&mode:modes) if(mode[0]<q || mode[1]<=0) throw std::runtime_error("invalid trace support");
    auto axis=[&](bool horizontal) {
        std::vector<State> out(cap+5);
        auto prescribed=[&](double t) {
            const int axis_id=horizontal?(sx>0?0:1):(sy>0?2:3);
            double value=0.;
            for(const auto &mode:modes) value+=mode[axis_id+2]*metric.smooth((t-mode[0])/mode[1])[0];
            return sx*sy*value;
        };
        auto project=[&](State z,double t) {
            if(horizontal){z[0]=t;z[4]=prescribed(t);z[5]=1.;}
            else {z[3]=t;z[1]=prescribed(t);z[2]=1.;}
            return z;
        };
        auto ev=[&](State z,double t) {
            z=project(z,t);
            auto v=rhs(z,metric);
            if(horizontal){v[3]=-z[4];v[4]=0.;v[5]=0.;}
            else {v[0]=-z[1];v[1]=0.;v[2]=0.;}
            return v;
        };
        auto add=[](State z,State d,double k){for(int l=0;l<6;++l)z[l]+=k*d[l];return z;};
        out[0]=base(0,0);
        for(int i=0;i<cap+4;++i){
            double t=i*h;
            if(t+h<=q){out[i+1]=horizontal?base(t+h,0):base(0,t+h);continue;}
            auto v=out[i];
            auto k1=ev(v,t);
            auto k2=ev(add(v,k1,h/2),t+h/2);
            auto k3=ev(add(v,k2,h/2),t+h/2);
            auto k4=ev(add(v,k3,h),t+h);
            for(int l=0;l<6;++l)v[l]+=h*(k1[l]+2*k2[l]+2*k3[l]+k4[l])/6;
            out[i+1]=project(v,t+h);
        }
        return out;
    };
    auto axis_a=axis(true),axis_b=axis(false);
    int l0=1,l1=0;
    for(int i=0;i<=cap;++i) {
        double a=h*i;
        int lo=a<=q?std::max(0,int(std::floor(q/h))-3):0;
        int hi=std::min(cap,int(std::ceil(std::sqrt(std::max(0.,cover*cover-a*a))/h))+2);
        lo=std::min(lo,hi); meta<<i<<" "<<lo<<" "<<hi<<"\n";
        for(int j=lo;j<=hi;++j) {
            double b=h*j;
            State z=base(a,b);
            if(std::max(a,b)>q) {
                if(i==0||j==0) {
                    z=i==0?axis_b[j]:axis_a[i];
                } else {
                    State le=(j>=l0&&j<=l1)?last[j]:base(a-h,b);
                    State low=(j>lo)?cur[j-1]:base(a,b-h);
                    State fl=(j>=l0&&j<=l1)?dl[j]:rhs(le,metric);
                    State fb=(j>lo)?dc[j-1]:rhs(low,metric);
                    for(int k=0;k<6;++k)z[k]=(k<3?le[k]+h*fl[k]:low[k]+h*fb[k]);
                    auto pred=rhs(z,metric);
                    for(int k=0;k<6;++k)z[k]=(k<3?le[k]+h*(fl[k]+pred[k])/2:low[k]+h*(fb[k]+pred[k])/2);
                }
            }
            if(!(std::isfinite(z[0])&&std::isfinite(z[3])&&std::abs(z[1]*z[4])<.97&&z[2]>0.&&z[5]>0.)) throw std::runtime_error("characteristic field left regular range");
            cur[j]=z;dc[j]=rhs(z,metric);
        }
        data.write(reinterpret_cast<const char*>(&cur[lo]),(hi-lo+1)*sizeof(State));
        cur.swap(last);dc.swap(dl);l0=lo;l1=hi;
    }
}
