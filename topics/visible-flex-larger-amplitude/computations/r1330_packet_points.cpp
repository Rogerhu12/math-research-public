// Numerical midpoint access to the actual archived R1330 Cartesian and chart jets.
#include <bits/stdc++.h>
namespace signed_world {
#include "199e704e_construction_bound.cpp"
}
using namespace signed_world;
namespace {
using namespace std;
thread_local string failure;
vector<double> right_cut;
double mid(H x){return x.a+.5*(x.b-x.a);}
int initialized=0;
const int ii[6]={0,1,0,2,1,0}, jj[6]={0,0,1,0,1,2};
double jet(const J& x,int k,double width){
    return mid(x.w[ii[k]][jj[k]])*(ii[k]==2||jj[k]==2?2.:1.)/pow(width,ii[k]);
}
void profile(double val,double* dst){
    if(!isfinite(val)||val < -1e-12 || val>1.+1e-12)throw runtime_error("material latitude outside [0,1]");
    val=clamp(val,0.,1.);J V{H(val)};V.w[1][0]=H(1);
    auto m=fixed_metric(V);
    double A=mid(m[1].w[0][0]), R=mid(m[0].w[0][0]);
    double Av=mid(m[1].w[1][0]), Rv=mid(m[0].w[1][0]);
    double L=1993./2000.,U=499./500.;
    if(val>L){
       double t=clamp((val-L)/(U-L),0.,1.),x=min(t,1.-t);
       double h=pow(x,5)*(126.+x*(-420.+x*(540.+x*(-315.+70.*x))));
       if(t>.5)h=1.-h;
       double hp=630.*pow(t*(1.-t),4)/(U-L);
       double radius=mid(polar_radius(H(val)));
       Rv=Rv+hp*(radius-R)+h*(-A-Rv);
       R+=h*(radius-R);
    }
    dst[0]=A;dst[1]=R;dst[2]=Av;dst[3]=Rv;
}
void evaluate(double t,double theta,double* xyz,double* chart,double* A){
    constexpr double half=1.570796326794896619231321691639751442;
    if(!isfinite(t)||!isfinite(theta)||t<0||t>1||theta<0||theta>half+1e-15)
        throw runtime_error("need native t in [0,1] and angle in first quadrant");
    const auto at=lower_bound(right_cut.begin(),right_cut.end(),t);
    const GCell& p=gram_cells[min(size_t(at-right_cut.begin()),gram_cells.size()-1)];
    const Block& b=data7[p.block];double width=mid(p.w);
    H s(clamp((t-mid(p.l))/width,0.,1.)),u(clamp(theta*N/half,0.,double(N)));
    int a=clamp(int(floor(mid(u))),0,N-1);
    H rad=p.off+p.ratio*s;
    array<J,3> raw{};
    bool needP=chart||A;
    if(xyz || (needP&&!p.p[8].empty())){
       raw=body(b,a,rad,u);for(auto& x:raw)x=scale_s(x,p.ratio);
    }
    if(needP){
        Angle phi(a,u);array<J,9> h;
        for(int j=0;j<9;j++)h[j]=form(p.p[j],phi,s,j==1||j==3||j==6);
        J t0(p.l+p.w*s);t0.w[1][0]=p.w;J angle(u*pi/H(2*N));angle.w[0][1]=H(1);
        J v=t0+h[0]+h[2]*h[4]+h[5]*h[7];
        J q=angle+h[1]+h[3]*h[4]+h[6]*h[7];
        if(!p.p[8].empty()){
            J dx=scale_s(fourier(b.cartesian[0],a,rad,u,false),p.ratio);
            v=v+h[8]*subtract(subtract(raw[0],dx)*(H(1)/mer_scale),t0);
            q=q+h[8]*arccorrection(a,u);
        }
        if(chart)for(int k=0;k<6;k++){chart[2*k]=jet(v,k,width);chart[2*k+1]=jet(q,k,width);}
        if(A)profile(mid(v.w[0][0]),A);
    }
    if(xyz){
        if(t>=.992){
            auto blend=fields(p,a,s,u);
            if(!blend.old)for(int j=0;j<3;j++)raw[j]=blend.X[j]+blend.weight*subtract(blend.Y[j],blend.X[j]);
        }
        for(int k=0;k<6;k++)for(int j=0;j<3;j++)xyz[3*k+j]=jet(raw[j],k,width);
    }
}
}
extern "C" const char* r1330_error(){return failure.c_str();}
extern "C" int r1330_init(const char* bodyfile,const char* matfile){
 try{
    if(initialized)throw std::runtime_error("initialize the library only once");
    char load[]="load",z[]="0",o[]="1";char name[]="r1330";
    char* args[]={name,const_cast<char*>(bodyfile),load,z,o};
    if(load_cartesian_world(5,args))throw std::runtime_error("Cartesian load failed");
    gram_packet(matfile);
    H R=polar_radius(ve);qcross=root((R-cap[2])*(R+cap[2]));
    rampcross=sq(cap[2])/(2*(R+qcross));
    vb=frac(199,200);ve=frac(9971,10000);
    for(auto& g:gram_cells)right_cut.push_back(mid(g.l)+mid(g.w));
    if(!std::is_sorted(right_cut.begin(),right_cut.end()))throw std::runtime_error("joint cell ordering");
    initialized=1;return 0;
 }catch(const std::exception& e){failure=e.what();return -1;}
}
extern "C" int r1330_batch(size_t n,const double* t,const double* theta,double* xyz,double* P,double* metric){
 try{
     if(!initialized||!t||!theta||!(xyz||P||metric))throw std::runtime_error("uninitialized or null input");
     for(size_t i=0;i<n;i++)evaluate(t[i],theta[i],xyz?xyz+18*i:nullptr,P?P+12*i:nullptr,metric?metric+4*i:nullptr);
     return 0;
 }catch(const std::exception&e){failure=e.what();return -1;}
}
extern "C" int r1330_metric(size_t n,const double* v,double* metric){
 try{
    if(!initialized||!v||!metric)throw std::runtime_error("bad profile call");
    for(size_t i=0;i<n;i++)profile(v[i],metric+4*i);return 0;
 }catch(const std::exception&e){failure=e.what();return -1;}
}
