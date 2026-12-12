// A periodic coframe supplies a single signed boundary integral for the true product-reference metric.
#include "product_curvature_prefix.hpp"
#include "full_static_metric.hpp"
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
using Cov=array<I,2>;
I pair2(const Cov&a,const Cov&b){return a[0]*b[0]+a[1]*b[1];}
Cov sym_product2(const V3&M,const Cov&a){return {M[0]*a[0]+M[1]*a[1],M[1]*a[0]+M[2]*a[1]};}
Cov inverse_apply(const V3&M,I det,const Cov&a){return {(M[2]*a[0]-M[1]*a[1])/det,(M[0]*a[1]-M[1]*a[0])/det};}
struct MetricFrame{
    V3 g,h,G;I base_det,det;array<Cov,3> dgamma,baseGamma,gamma,raised;
};
bool first(const Jet&A,int i,int j,I u,I v,MetricFrame&m){
    Minors mn{};I det=area2(A,mn);if(det.l<=0)return false;
    m.base_det=sq(factor)*det;m.g={factor*dot6(A[0],A[0]),factor*dot6(A[0],A[1]),factor*dot6(A[1],A[1])};
    m.h=static_tensor_jet(i,j,u,v);for(int n=0;n<3;n++)m.G[n]=(I(1)+full_alpha)*m.g[n]+m.h[n];
    m.det=both(m.G[0]*m.G[2]-sq(m.G[1]),sq(I(1)+full_alpha)*m.base_det+(I(1)+full_alpha)*(m.g[0]*m.h[2]+m.g[2]*m.h[0]-2*m.g[1]*m.h[1])+m.h[0]*m.h[2]-sq(m.h[1]));
    if(m.G[0].l<=0||m.det.l<=0)return false;
    auto x=static_tensor_jet(i,j,u,v,1,0),y=static_tensor_jet(i,j,u,v,0,1);
    m.dgamma={Cov{x[0]/I(2),x[1]-y[0]/I(2)},Cov{y[0]/I(2),x[2]/I(2)},Cov{y[1]-x[2]/I(2),y[2]/I(2)}};
    for(int n=0;n<3;n++){
        m.baseGamma[n]={factor*dot6(A[n+2],A[0]),factor*dot6(A[n+2],A[1])};m.raised[n]=inverse_apply(m.g,m.base_det,m.baseGamma[n]);
        for(int k=0;k<2;k++)m.gamma[n][k]=(I(1)+full_alpha)*m.baseGamma[n][k]+m.dgamma[n][k];
    }
    return true;
}
bool curvature(const Jet&A,int i,int j,I u,I v,I&k){
    MetricFrame m;I base;if(!first(A,i,j,u,v,m)||!gauss(A,base))return false;
    auto xx=static_tensor_jet(i,j,u,v,2,0),xy=static_tensor_jet(i,j,u,v,1,1),yy=static_tensor_jet(i,j,u,v,0,2);
    array<Cov,3> res;
    for(int e=0;e<3;e++){Cov t=sym_product2(m.h,m.raised[e]);res[e]={m.dgamma[e][0]-t[0],m.dgamma[e][1]-t[1]};}
    auto diff=[&](int a,int b){
        return pair2(m.raised[a],sym_product2(m.h,m.raised[b]))-pair2(m.raised[a],m.dgamma[b])-pair2(m.dgamma[a],m.raised[b])-pair2(res[a],inverse_apply(m.G,m.det,res[b]));
    };
    I lin=xy[1]-(yy[0]+xx[2])/I(2),hess=(I(1)+full_alpha)*factor*(dot6(A[2],A[4])-dot6(A[3],A[3]));
    I direct=hess+lin-pair2(m.gamma[0],inverse_apply(m.G,m.det,m.gamma[2]))+pair2(m.gamma[1],inverse_apply(m.G,m.det,m.gamma[1]));
    I corrected=(I(1)+full_alpha)*base*m.base_det+lin+diff(0,2)-diff(1,1);
    k=both(direct,corrected)/m.det;return true;
}
bool signed_flux(const Jet&A,int i,int j,I u,I v,int d,I&coef){
    MetricFrame m;if(!first(A,i,j,u,v,m))return false;
    coef=((m.G[1]/m.G[0])*m.gamma[d][0]-m.gamma[d][1])/root(m.det);return true;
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
    c.visits++;I k,lap,u(x,X),v(y,Y);auto jet=tensor_jet(i,j,u,v);bool ok=curvature(jet,i,j,u,v,k);double b=0;
    if(ok){auto norm=sq(radius)*k;b=max(abs(norm.l),abs(norm.h));}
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
    read_full_tensor();vector<int> cells(nx*ny);for(int&i:cells)if(!(m>>i)||(i!=0&&i!=1))return 6;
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
