// A periodic coframe supplies a single signed boundary integral for the true product-reference metric.
#include "product_curvature_prefix.hpp"
#include "static_log_factor.hpp"
using Six=array<I,6>;using Jet=array<Six,5>;I weight[6],factor,radius;
I dot6(const Six&a,const Six&b){I x=0;for(int k=0;k<6;k++)x=x+weight[k]*a[k]*b[k];return x;}
Jet tensor_jet(int i,int j,I u,I v){
    Jet out{};int dx[5]={1,0,2,1,0},dy[5]={0,1,0,1,2};
    for(int p=0;p<5;p++)for(int m=0;m<2;m++){
        V3 z=power_value(physical,m,m,i,j,u,v,dx[p],dy[p]);
        for(int k=0;k<3;k++)out[p][3*m+k]=z[k];
    }
    return out;
}
using Minors=array<array<I,6>,6>;
I area2(const Jet&A,Minors&z){
    I d=0;for(int a=0;a<6;a++)for(int b=a+1;b<6;b++){
        z[a][b]=A[0][a]*A[1][b]-A[0][b]*A[1][a];d=d+weight[a]*weight[b]*sq(z[a][b]);
    }
    return d;
}
bool gauss(const Jet&A,I&k){
    Minors z{};I det=area2(A,z);if(det.l<=0)return false;
    // Subtraction of any constant tangent vector from each Hessian row leaves every alternating triple unchanged.
    I g0=dot6(A[0],A[0]),g1=dot6(A[0],A[1]),g2=dot6(A[1],A[1]);
    array<Six,3> B;double m0=mid(g0),m1=mid(g1),m2=mid(g2),dm=m0*m2-m1*m1;
    for(int b=0;b<3;b++){
        double x=0,y=0;if(dm>0){
            double s=mid(dot6(A[b+2],A[0])),t=mid(dot6(A[b+2],A[1]));
            x=(s*m2-t*m1)/dm;y=(t*m0-s*m1)/dm;
        }
        for(int n=0;n<6;n++)B[b][n]=A[2+b][n]-x*A[0][n]-y*A[1][n];
    }
    I top=0;for(int a=0;a<6;a++)for(int b=a+1;b<6;b++)for(int c=b+1;c<6;c++){
        I h[3];for(int n=0;n<3;n++)h[n]=z[a][b]*B[n][c]-z[a][c]*B[n][b]+z[b][c]*B[n][a];
        top=top+weight[a]*weight[b]*weight[c]*(h[0]*h[2]-sq(h[1]));
    }
    k=top/(factor*sq(det));return true;
}
bool connection(const Jet&A,int d,I&coef){
    Minors m{};I det=area2(A,m),g=dot6(A[0],A[0]);if(det.l<=0||g.l<=0)return false;
    I f=dot6(A[0],A[1]);const auto&h=A[d==0?2:3];coef=(f*(dot6(h,A[0])/g)-dot6(h,A[1]))/root(det);return true;
}
bool laplacian(const Jet&A,int i,int j,I u,I v,I&lap){
    Minors minors{};I det=area2(A,minors);if(det.l<=0)return false;
    I a=dot6(A[0],A[0]),b=dot6(A[0],A[1]),c=dot6(A[1],A[1]),fx=logjet(i,j,u,v,1,0),fy=logjet(i,j,u,v,0,1);
    I lifted0=(c*fx-b*fy)/det,lifted1=(a*fy-b*fx)/det;array<I,3> H;
    int dx[3]={2,1,0},dy[3]={0,1,2};
    for(int e=0;e<3;e++)H[e]=logjet(i,j,u,v,dx[e],dy[e])-dot6(A[e+2],A[0])*lifted0-dot6(A[e+2],A[1])*lifted1;
    lap=(c*H[0]-2*b*H[1]+a*H[2])/(factor*det);return true;
}
bool signed_flux(const Jet&A,int i,int j,I u,I v,int d,I&coef){
    if(!connection(A,d,coef))return false;Minors m{};I det=area2(A,m);if(det.l<=0)return false;
    I a=dot6(A[0],A[0]),b=dot6(A[0],A[1]),c=dot6(A[1],A[1]),fx=logjet(i,j,u,v,1,0),fy=logjet(i,j,u,v,0,1);
    coef=coef+(d==0?(a*fy-b*fx):(b*fy-c*fx))/(I(2)*root(det));return true;
}
I edge(int i,int j,int d,int side,double a,double b,int depth){
    int n=d==0?physical.nx:physical.ny;I z=side;I u=d==0?I(a,b):z,v=d==0?z:I(a,b);I val;
    bool ok=signed_flux(tensor_jet(i,j,u,v),i,j,u,v,d,val);
    if(ok&&(val.h-val.l<.012||depth>=9))return (I(b)-I(a))*val/I(n);
    if(depth>=18)throw 65;
    double c=(a+b)*.5;return edge(i,j,d,side,a,c,depth+1)+edge(i,j,d,side,c,b,depth+1);
}
struct CountK {long long visits=0,passed=0,left=0;double bound=0;};
void cover(int i,int j,double x,double X,double y,double Y,int depth,CountK&c){
    c.visits++;I k,lap,u(x,X),v(y,Y);auto jet=tensor_jet(i,j,u,v);bool ok=gauss(jet,k)&&laplacian(jet,i,j,u,v,lap);double b=0;
    if(ok){auto norm=sq(radius)*(k-lap/I(2))/exp_logjet(logjet(i,j,u,v,0,0));b=max(abs(norm.l),abs(norm.h));}
    if(ok&&b<1){c.passed++;c.bound=max(c.bound,b);return;}
    if(depth>=23||c.visits>=55000){c.left++;return;}
    if(X-x>=Y-y){double m=(x+X)*.5;cover(i,j,x,m,y,Y,depth+1,c);cover(i,j,m,X,y,Y,depth+1,c);}
    else{double m=(y+Y)*.5;cover(i,j,x,X,y,m,depth+1,c);cover(i,j,x,X,m,Y,depth+1,c);}
}
int main(){
    int nx,ny,wo,co;long long rn,rd;ifstream m("reference-curvature.meta");
    if(!(m>>nx>>ny>>wo>>co>>rn>>rd)||nx!=97||ny!=101||wo<0||wo>8||co<=0||rn<1||rd<1||rn>=(1LL<<53)||rd>=(1LL<<53))return 4;
    for(int i=0;i<6;i++)weight[i]=I(i<3?8-wo:wo)/I(8);
    factor=I(co)/I(1048576);radius=I(double(rn))/I(double(rd));
    ifstream raw("reference-pair.f64",ios::binary);physical={5,nx,ny,3,2,{}};read_values(raw,physical.c,size_t(2)*nx*ny*3);
    if(raw.peek()!=ifstream::traits_type::eof())return 5;
    read_logfactor();vector<int> cells(nx*ny);for(int&i:cells)if(!(m>>i)||(i!=0&&i!=1))return 6;
    vector<CountK> result(nx*ny);vector<I> flux(nx*ny,I(0));int nedge=0;
    #pragma omp parallel for schedule(dynamic,1) num_threads(3) reduction(+:nedge)
    for(int t=0;t<nx*ny;t++){
        int i=t/ny,j=t%ny;box_power_cache.clear();CountK&k=result[t];
        auto on=[&](int x,int y){return cells[wrap_index(x,nx)*ny+wrap_index(y,ny)]!=0;};
        if(on(i,j)){
            if(!on(i,j-1)){flux[t]=flux[t]+edge(i,j,0,0,0,1,0);nedge++;}
            if(!on(i+1,j)){flux[t]=flux[t]+edge(i,j,1,1,0,1,0);nedge++;}
            if(!on(i,j+1)){flux[t]=flux[t]-edge(i,j,0,1,0,1,0);nedge++;}
            if(!on(i-1,j)){flux[t]=flux[t]-edge(i,j,1,0,0,1,0);nedge++;}
        }
        cover(i,j,0,1,0,1,0,k);
    }
    CountK total;I sum=0;for(int i=0;i<nx*ny;i++){sum=sum+flux[i];total.visits+=result[i].visits;total.passed+=result[i].passed;total.left+=result[i].left;total.bound=max(total.bound,result[i].bound);}
    ofstream s("world/directed-signed-curvature-mass-and-pointwise-cap.txt");s<<setprecision(17)<<nedge<<" "<<sum.l<<" "<<sum.h<<" "<<total.visits<<" "<<total.passed<<" "<<total.left<<" "<<total.bound<<"\n";
    return 0;
}
