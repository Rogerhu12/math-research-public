// Exact finite R1005 reference-path integrand. All physical knots, complex
// velocity coefficients, corrections and quadrature nodes come from Python.
#include <algorithm>
#include <cmath>
#include <cstddef>
#include <complex>

struct Curve {
    const double* knots;
    const double* coefficients; // contiguous [count,6,2] real/imag
    int count;
    double low,high,adjust_x,adjust_z;
};
struct Clock { double start,end,rate,length,ease; };

static inline double clamp01(double t) { return std::max(0.,std::min(1.,t)); }
static inline double w5(double t) { return t*t*t*(10.+t*(-15.+6.*t)); }
static inline double w5p(double t) { return 30.*t*t*(1.-t)*(1.-t); }
static inline double intw(double t) { return t*t*t*t*(2.5+t*(-3.+t)); }

static inline void clock_value(const Clock& c,double x,double& a,double& d) {
    if (x<=0.) { a=c.start; d=0.; return; }
    if (x>=c.length) { a=c.end; d=0.; return; }
    if (x<c.ease) {
        double t=x/c.ease;
        a=c.start+c.rate*c.ease*intw(t); d=c.rate*w5(t);
    } else if (x>c.length-c.ease) {
        double t=(c.length-x)/c.ease;
        a=c.end-c.rate*c.ease*intw(t); d=c.rate*w5(t);
    } else { a=c.start+c.rate*(x-c.ease/2.); d=c.rate; }
}

static inline void transition(double x,double lo,double hi,double a,double b,double& y,double& d) {
    double t=(x-lo)/(hi-lo);
    y=a+(b-a)*w5(t);d=(b-a)*w5p(t)/(hi-lo);
}

static inline void arm_angle(double x,int arm,const double* sc,const Clock* clk,double& a,double& d) {
    if (x<=.02) { a=0.;d=0.; }
    else if (x<=.068) transition(x,.02,.068,0.,.02,a,d);
    else if (x<=sc[0]) transition(x,.068,sc[0],.02,.020001,a,d);
    else if (x<sc[3]) {
        int i=x<sc[1]?0:x<sc[2]?1:2;
        clock_value(clk[i],x-sc[i],a,d);a=.020001+arm*a;d*=arm;
    } else if (x<11.8) transition(x,sc[3],11.8,.020001,.020002,a,d);
    else clock_value(clk[3],x-11.8,a,d);
}

static inline void velocity(const Curve& c,double x,int& i,double& vx,double& vz) {
    if (x<c.knots[i] || x>=c.knots[i+1]) {
        if (i+1<c.count && x>=c.knots[i+1] && x<c.knots[i+2]) ++i;
        else if (i>0 && x>=c.knots[i-1] && x<c.knots[i]) --i;
        else {
            i=int(std::upper_bound(c.knots,c.knots+c.count+1,x)-c.knots)-1;
            i=std::clamp(i,0,c.count-1);
        }
    }
    double t=(x-c.knots[i])/(c.knots[i+1]-c.knots[i]);
    const double* coeff=c.coefficients+12*i;
    vx=coeff[10];vz=coeff[11];
    for(int k=4;k>=0;--k) { vx=vx*t+coeff[2*k];vz=vz*t+coeff[2*k+1]; }
    double b=clamp01((x-c.low)/(c.high-c.low));
    double d=w5p(b)/(c.high-c.low);
    vx+=c.adjust_x*d;vz+=c.adjust_z*d;
}

extern "C" void r1005_paths(
    const double* s,int n,const int* origins,int m,const double* uq,const double* weights,
    const double* drift,const double* drift_d,const double* axial_d,int nq,
    const double* cuts,double semilength,double first,double last,
    const double* sc,const Clock* clk,const Curve* cv,double* output,int nthreads) {
    const double period=cuts[8];
    #pragma omp parallel for schedule(dynamic,1) num_threads(nthreads)
    for(int walk=0;walk<2*m;++walk) {
        int direction=walk/m;
        int i=origins[walk%m];
        for(int j=0;j<n;++j) {
            double h=s[j]-s[i];
            if(h<0.)h+=period;
            if(direction && h!=0.)h-=period;
            const double step=h/(last-first);
            int block=0, cursor[3]={0,0,0};
            double accumulated=0.;
            for(int k=0;k<nq;++k) {
                double z=s[i]+step*(uq[k]-first);
                if(z>=period)z-=period;
                if(z<0.)z+=period;
                if(z<cuts[block] || z>=cuts[block+1])
                    block=std::clamp(int(std::upper_bound(cuts,cuts+9,z)-cuts)-1,0,7);
                double x=z-cuts[block],px,pz,nx,nz,dx,dz;
                if(block==0 || block==4) {
                    int arm=block==0?1:-1, c=block==0?0:1;
                    double signed_x=arm*(x-semilength),sg=signed_x<0.?-1.:1.;
                    double t=std::abs(signed_x),a,b;
                    arm_angle(t,arm,sc,clk,a,b);
                    a*=arm*sg;
                    double sn=std::sin(a),cs=std::cos(a);
                    nx=arm*sn;nz=-arm*cs;dx=arm*cs*b;dz=arm*sn*b;
                    velocity(cv[c],t,cursor[c],px,pz);
                    px*=arm;pz*=sg; // conjugation of lower source then traversal
                } else if(block==2 || block==6) {
                    double side=block==2?1.:-1.;
                    px=0.;pz=-side;nx=-side;nz=0.;dx=dz=0.;
                } else {
                    int side=(block==1||block==3)?1:-1;
                    int arm=(block==1||block==7)?1:-1;
                    int dir=(block==1||block==5)?1:-1;
                    double t=dir==1?x:clk[4].length-x,a,b;
                    clock_value(clk[4],t,a,b);
                    velocity(cv[2],t,cursor[2],px,pz);
                    px*=side*dir;pz*=arm*dir;
                    double sn=std::sin(a),cs=std::cos(a);
                    nx=side*sn;nz=-arm*cs;dx=side*cs*dir*b;dz=arm*sn*dir*b;
                }
                double vx=(px+drift[k]*dx)*step+drift_d[k]*nx;
                double vz=(pz+drift[k]*dz)*step+drift_d[k]*nz;
                accumulated+=weights[k]*std::sqrt(vx*vx+vz*vz+axial_d[k]*axial_d[k]);
            }
            output[(std::size_t(direction)*n+i)*n+j]=accumulated;
        }
    }
}
