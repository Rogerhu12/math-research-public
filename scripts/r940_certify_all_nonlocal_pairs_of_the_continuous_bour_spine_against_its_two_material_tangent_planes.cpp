// Include the exact trigonometric factor and arithmetic, with both previous entry points disabled.
#define main unused_factor_main
#include "factor_include.hpp"
#undef main
using V3=array<I,3>;
I dot(V3 a,V3 b){I v=0;for(int i=0;i<3;i++)v=v+a[i]*b[i];return v;}
I sum2(V3 a){return sq(a[0])+sq(a[1])+sq(a[2]);}
V3 cyl(I a,I b,I c,Pair z){return {a*z.c-b*z.s,a*z.s+b*z.c,c};}
struct Part{I a,b,z,da,db,dz,th,dt,phi,zz,phi1,zz1,speed;};
Part part(I u,I v,const PolyStation &st){
    I w=sq(v),om=root(st.st.S),R=p[9];auto o=inputs<2>(u,true);
    auto m=rad(square(o.d)+square(o.w)),r=(I(1)/om)*rad(square(o.f)-J<2>(w));
    auto e=physical_eta(u,w,st,o);
    J<2> pu=v*(m*e)/(r*o.f),zu=(-om)*(r*m*e)/o.f;
    J<2> nt=(v/st.st.S)*o.d/(r*m),nz=(-I(1)/om)*o.d/m;
    auto a=r-R*e,b=R*nt,th=pu+om*o.gp;
    I gauge=0;int sa[]={4,5,6,11,13},ca[]={7,8,10,12,14};
    for(int i=0;i<5;i++){auto tr=sc(I(i+1)*u);gauge=gauge+p[sa[i]]*tr.s+p[ca[i]]*tr.c;}
    I z=v*gauge+R*nz.a[0];
    I da=a.a[1]-th.a[0]*b.a[0],db=b.a[1]+th.a[0]*a.a[0],dz=zu.a[0]+v*o.gp.a[0]+R*nz.a[1];
    I v2=sum2({da,db,dz});
    return {a.a[0],b.a[0],z,da,db,dz,om*gauge,th.a[0],pu.a[0],zu.a[0],pu.a[1],zu.a[1],out(0,sqrt(max(0.,v2.h)))};
}
struct Site{V3 Y,T;I arc;};
struct Result{long long near=0,far=0,left=0,right=0,open=0;double minMargin=1e9;};
I sym(double v){return {-v,v};}
Result sweep(I V,int N,ofstream &pending,int id){
    const PolyStation &st=poly(V);vector<Site> site(N);vector<Part> curve(N);I dx=2*PI/I(N);
    vector<I> pp(N/2+1),zz(N/2+1);vector<double> arc(N+1);
    for(int i=0;i<N;i++){
        I ab=hull(dx*I(i),dx*I(i+1));curve[i]=part(ab,V,st);
        if(i<N/2){
            Part midpt=part(dx*(I(i)+I(.5)),V,st);
            const auto& b=curve[i];
            I ep=sq(dx)*(I(b.phi1.h)-I(b.phi1.l))/8,ez=sq(dx)*(I(b.zz1.h)-I(b.zz1.l))/8;
            pp[i+1]=pp[i]+dx*midpt.phi+sym(ep.h);zz[i+1]=zz[i]+dx*midpt.zz+sym(ez.h);
        }
        arc[i+1]=(I(arc[i])+dx*curve[i].speed).h;
    }
    vector<I> arcb(N+1);
    for(int i=0;i<N;i++)arcb[i+1]=arcb[i]+dx*I(curve[i].speed.h);
    for(int i=0;i<N;i++){
        const auto &b=curve[i];
        I phi=(i<N/2?pp[i]:pp[N/2]-pp[i-N/2])+I(0,dx.h)*b.phi;
        I z=(i<N/2?zz[i]:zz[N/2]-zz[i-N/2])+I(0,dx.h)*b.zz;
        auto tr=sc(phi+b.th);
        site[i]={cyl(b.a,b.b,z+b.z,tr),cyl(b.da,b.db,b.dz,tr),b.speed};
    }
    I s=I(53555)/100000,critical=4*sq(s);Result res;
    for(int i=0;i<N;i++){
        for(int j=i;j<N;j++){
            I h1=arcb[j+1]-arcb[i],h2=(arcb[N]-arcb[j])+arcb[i+1];
            if(min(h1.h,h2.h)<(PI*s).l){res.near++;continue;}
            V3 d;for(int k=0;k<3;k++)d[k]=site[j].Y[k]-site[i].Y[k];
            I cd=sum2(d);if(cd.l>critical.h){res.far++;continue;}
            I a=dot(d,site[i].T);if(a.l>0||a.h<0){res.left++;continue;}
            I b=dot(d,site[j].T);if(b.l>0||b.h<0){res.right++;continue;}
            res.open++;
            pending<<id<<" "<<i<<" "<<j<<" "<<N<<" "<<V.l<<" "<<V.h<<"\n";
        }
    }
    return res;
}
int nonlocal_main(int argc,char**argv){
    int group=stoi(argv[1]),groups=stoi(argv[2]),nv=stoi(argv[3]),nu=stoi(argv[4]);
    ifstream f("actual-bour-parameters.txt");for(I&a:p){double x;f>>x;a=I(x);}double v0,v1;f>>v0>>v1;if(v0>v1)swap(v0,v1);if(!f)return 2;
    make_table();algebra();
    ofstream holes("world/nonlocal-open-"+to_string(group)+".txt"),receipt("world/nonlocal-counts-"+to_string(group)+".txt");
    holes<<setprecision(17);receipt<<setprecision(17);
    for(int k=group;k<nv;k+=groups){
        I v=hull(I(v0)+(I(v1)-I(v0))*I(k)/I(nv),I(v0)+(I(v1)-I(v0))*I(k+1)/I(nv));
        Result res=sweep(v,nu,holes,k);auto total=res.near+res.far+res.left+res.right+res.open;
        if(total!=(long long)nu*(nu+1)/2)return 3;
        receipt<<k<<" "<<res.near<<" "<<res.far<<" "<<res.left<<" "<<res.right<<" "<<res.open<<endl;
        if(k%(groups*8)==group)cout<<"complete same-pitch pairs slab "<<k<<" "<<res.near<<" "<<res.far<<" "<<res.left<<" "<<res.right<<" "<<res.open<<endl;
    }
    return 0;
}
int main(int argc,char**argv){return nonlocal_main(argc,argv);}
