// Outward binary64 interval arithmetic for the actual Bour spine. Only arithmetic and square root are used for enclosures.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <map>
#include <vector>
using namespace std;
struct I {
    double l,h;
    I(double x=0):l(x),h(x){}
    I(double a,double b):l(a),h(b){}
};
I out(double a,double b){
    if (!(isfinite(a)&&isfinite(b))) throw 1;
    double e=(abs(a)+abs(b)+1e-290)*0x1p-49;
    return I(a-e,b+e);
}
I operator+(I a,I b){return out(a.l+b.l,a.h+b.h);}
I operator-(I a,I b){return out(a.l-b.h,a.h-b.l);}
I operator-(I a){return I(-a.h,-a.l);}
I operator*(I a,I b){
    double v=a.l*b.l,w=a.h*b.h,x=a.l*b.h,y=a.h*b.l;
    return out(min(min(v,w),min(x,y)),max(max(v,w),max(x,y)));
}
I operator/(I a,I b){if(b.l<=0&&b.h>=0)throw 1;return a*out(1/b.h,1/b.l);}
I sq(I a){double z=max(a.l*a.l,a.h*a.h);if(a.l<=0&&a.h>=0)return I(0,out(0,z).h);return out(min(a.l*a.l,a.h*a.h),z);}
I root(I a){if(a.l<=0)throw 1;return out(sqrt(a.l),sqrt(a.h));}
I hull(I a,I b){return {min(a.l,b.l),max(a.h,b.h)};}
I both(I a,I b){I k(max(a.l,b.l),min(a.h,b.h));if(k.l>k.h)throw 2;return k;}
double mid(I a){return .5*(a.l+a.h);}
double mag(I a){return max(abs(a.l),abs(a.h));}
const I PI(0x1.921fb54442d17p+1,0x1.921fb54442d19p+1);
const int NT=8192;
I knots[NT],sn[NT],cs[NT],p[17];
struct Pair{I s,c;};
Pair rotate(I s,I c,int j){
    switch((j%4+4)%4){case 0:return {s,c};case 1:return {c,-s};case 2:return {-s,-c};default:return {-c,s};}
}
void make_table(){
    for(int i=0;i<NT;i++){
        knots[i]=2*PI*I(i)/I(NT);int k=(i+NT/8)/(NT/4);
        I d=knots[i]-PI*I(k)/2,x2=sq(d),ts=d,tc=1,s=d,c=1;
        assert(mag(d)<.79);
        for(int n=1;n<=10;n++){
            ts=-ts*x2/I((2*n)*(2*n+1));tc=-tc*x2/I((2*n)*(2*n-1));s=s+ts;c=c+tc;
        }
        // Degree 21 for sine and 20 for cosine. Their next possible errors are < 1/22!.
        I rem(-1e-19,1e-19);auto sc=rotate(s+rem,c+rem,k);sn[i]=sc.s;cs[i]=sc.c;
    }
}
Pair sc(I x){
    long j=lround(mid(x)*(NT/(2*mid(PI))));long d=j%NT;if(d<0)d+=NT;
    long per=(j-d)/NT;
    I v=x-(knots[d]+2*PI*I(per)),v2=sq(v);
    if(mag(v)>.6)throw 1;
    I s=v*(1-v2/6*(1-v2/20*(1-v2/42)));
    I c=1-v2/2*(1-v2/12*(1-v2/30));
    I r=v2*v2*v2*v2;I csrem(0,(r/40320).h),ssrem(0,(r*I(mag(v))/362880).h);
    // Taylor absolute remainders with the missing zero coefficient included.
    c=c+I(-csrem.h,csrem.h);s=s+I(-ssrem.h,ssrem.h);
    return {sn[d]*c+cs[d]*s,cs[d]*c-sn[d]*s};
}
const int fact[]={1,1,2,6,24,120,720};
template<int N>struct J{array<I,N+1>a{};J(I x=0){a[0]=x;}};
template<int N>J<N>operator+(J<N>x,J<N>y){for(int i=0;i<=N;i++)x.a[i]=x.a[i]+y.a[i];return x;}
template<int N>J<N>operator-(J<N>x,J<N>y){for(int i=0;i<=N;i++)x.a[i]=x.a[i]-y.a[i];return x;}
template<int N>J<N>operator*(J<N>x,J<N>y){J<N>z;for(int i=0;i<=N;i++)for(int j=0;j<=i;j++)z.a[i]=z.a[i]+x.a[j]*y.a[i-j];return z;}
template<int N>J<N>operator*(I x,J<N>y){for(I &a:y.a)a=x*a;return y;}
template<int N>J<N>operator/(J<N>x,J<N>y){J<N>z;for(int i=0;i<=N;i++){I d=x.a[i];for(int j=1;j<=i;j++)d=d-y.a[j]*z.a[i-j];z.a[i]=d/y.a[0];}return z;}
template<int N>J<N> square(J<N>x){auto z=x*x;z.a[0]=sq(x.a[0]);return z;}
template<int N>J<N> rad(J<N>x){J<N>z;z.a[0]=root(x.a[0]);for(int i=1;i<=N;i++){I d=x.a[i];for(int j=1;j<i;j++)d=d-z.a[j]*z.a[i-j];z.a[i]=d/(2*z.a[0]);}return z;}
template<int N>struct Data{J<N>f,d,w,gp;};
template<int N>Data<N> inputs(I u,bool gauge){
    Data<N> o;o.f=J<N>(p[0]);int ai[]={4,5,6,11,13},bi[]={7,8,10,12,14};
    for(int k=1;k<=(gauge?5:4);k++){
        auto v=sc(I(k)*u);J<N>s,c;int power=1;
        for(int i=0;i<=N;i++){
            auto z=rotate(v.s,v.c,i);I scale=I(power)/I(fact[i]);s.a[i]=scale*z.s;c.a[i]=scale*z.c;power*=k;
        }
        if(k==2 || k==4){I coeff=k==2?p[1]:p[2];o.f=o.f+coeff*s;o.d=o.d+(I(k)*coeff)*c;}
        if(k==1 || k==3){I coeff=k==1?I(-1):-3*p[3];o.w=o.w+coeff*s;}
        if(gauge)o.gp=o.gp+(I(k)*p[ai[k-1]])*c-(I(k)*p[bi[k-1]])*s;
    }
    return o;
}
template<int N>J<N> ratio(Data<N>o,I v2){return square(o.d*o.f)/((square(o.d)+square(o.w))*(square(o.f)-J<N>(v2)));}
struct Station{I u,S;};
map<double,Station> rootcache;
Station stationary(double v2){
    auto it=rootcache.find(v2);if(it!=rootcache.end())return it->second;
    double a=-.09,b=.09;
    auto sp=[&](I u){return ratio(inputs<1>(u,false),v2).a[1];};
    if(!(sp(I(a)).l>0&&sp(I(b)).h<0))throw 3;
    for(int i=0;i<48;i++){double m=(a+b)*.5;I s=sp(I(m));if(s.l>0)a=m;else if(s.h<0)b=m;else break;}
    I uu(a,b);I S=ratio(inputs<0>(uu,false),v2).a[0];return rootcache[v2]={uu,S};
}
Station for_slab(I V){
    I v2=sq(V);v2.l=max(0.,v2.l);
    Station lo=stationary(v2.l),hi=stationary(v2.h);
    // The unique peak in the registered half period is known. On the central bracket f,d>0.
    // At every fixed u there d/da (S_u/S)=-2fd/(f^2-a)^2<0, a=v^2.
    // Its unique peak moves left, while its value increases since partial_a S>0.
    return {hull(lo.u,hi.u),I(lo.S.l,hi.S.h)};
}
J<2> eta_raw(J<2>S,I star,int sign){
    auto d=J<2>(1)-S/J<2>(star);return I(sign)*rad(d);
}
J<2> eta_div(I u,I v2,Station st,int j,int M){
    I root0=st.u+I(j)*PI,x=u-root0;
    array<I,3>A{};
    for(int k=0;k<M;k++){
        I l=I(k)/I(M),r=I(k+1)/I(M),t=hull(l,r);
        I path=root0+t*x;
        // The root translates by j*pi and S is pi-periodic; keep path local to this root.
        J<4> S=ratio(inputs<4>(path,false),v2);
        I lp=l,rp=r;
        for(int n=0;n<3;n++){
            I weight=(rp-lp)/I(n+1)-(rp*r-lp*l)/I(n+2);
            A[n]=A[n]-weight*I(fact[n+2])*S.a[n+2]/st.S;
            lp=lp*l;rp=rp*r;
        }
    }
    J<2> a;a.a={A[0],A[1],A[2]/2};J<2> X;X.a={x,I(1),I(0)};
    return I((j%2)?-1:1)*(X*rad(a));
}
J<2> eta(I u,I v2,Station st,J<2>s){
    int j=lround((mid(u)-mid(st.u))/mid(PI));I x=u-st.u-I(j)*PI;
    bool has=false;J<2> w;
    if(x.l>0||x.h<0)try{w=eta_raw(s,st.S,((j%2)?-1:1)*(x.l>0?1:-1));has=true;}catch(int e){if(e!=1)throw;}
    if(mag(x)<.14 && (!has || mag(w.a[2])>12 || mag(w.a[1])>5)){
        for(int M: {1,4,12})try{
            J<2> a=eta_div(u,v2,st,j,M);
            if(!has){w=a;has=true;}else for(int i=0;i<3;i++)w.a[i]=both(w.a[i],a.a[i]);
            if(mag(w.a[2])<12 && mag(w.a[1])<5)break;
        }catch(int e){if(e!=1)throw;}
    }
    if(!has)throw 1;
    return w;
}
struct Proof{I test,spd,area;};
Proof focal(I u,I V,Station st){
    I w=sq(V),om=root(st.S),R=p[9];auto o=inputs<2>(u,true);
    auto m=rad(square(o.d)+square(o.w)),r=(I(1)/om)*rad(square(o.f)-J<2>(w));
    auto e=eta(u,w,st,ratio(o,w));
    auto pu=V*(m*e)/(r*o.f),zu=(-om)*(r*m*e)/o.f;
    auto nt=(V/st.S)*o.d/(r*m);auto nz=(-I(1)/om)*o.d/m;
    auto a=r-R*e,b=R*nt,th=pu+om*o.gp,zz=zu+V*o.gp;
    array<I,3>D={a.a[1]-th.a[0]*b.a[0],b.a[1]+th.a[0]*a.a[0],zz.a[0]+R*nz.a[1]};
    array<I,3>DD={2*a.a[2]-2*th.a[0]*b.a[1]-th.a[1]*b.a[0]-sq(th.a[0])*a.a[0],
        2*b.a[2]+2*th.a[0]*a.a[1]+th.a[1]*a.a[0]-sq(th.a[0])*b.a[0],zz.a[1]+2*R*nz.a[2]};
    I ds=sq(D[0])+sq(D[1])+sq(D[2]),area=0;
    for(int j=0;j<3;j++)area=area+sq(D[(j+1)%3]*DD[(j+2)%3]-D[(j+2)%3]*DD[(j+1)%3]);
    I radius=I(53555)/I(100000);
    return {ds*ds*ds-sq(radius)*area,ds,area};
}
struct Cell{I u,v;int depth;};
int main(int argc,char**argv){
    static_assert(numeric_limits<double>::is_iec559);
    if(argc!=6)return 2;
    int group=stoi(argv[1]),ng=stoi(argv[2]),nv=stoi(argv[3]),nu=stoi(argv[4]),budget=stoi(argv[5]);
    double start,stop;ifstream config("actual-bour-parameters.txt");
    for(I &a:p){double v;config>>v;a=I(v);}config>>start>>stop;if(!config)return 2;
    if(start>stop)swap(start,stop);
    make_table();
    for(int j=0;j<9;j++){I u(-.09+.02*j,-.07+.02*j);auto data=inputs<0>(u,false);assert(data.d.a[0].l>0&&data.f.a[0].l>0);}
    ofstream hist("world/core-curvature-subdomain-"+to_string(group)+".txt");
    ofstream pending("world/core-curvature-unresolved-"+to_string(group)+".txt");
    hist<<setprecision(17);pending<<setprecision(17);
    long long total=0,covered=0,bad=0,unresolved=0;
    for(int k=group;k<nv;k+=ng){
        I vleft=I(start)+(I(stop)-I(start))*I(k)/I(nv),vright=I(start)+(I(stop)-I(start))*I(k+1)/I(nv);
        I V(vleft.l,vright.h);vector<Cell> todo;
        for(int i=0;i<nu;i++)todo.push_back({I((2*PI*I(i)/I(nu)).l,(2*PI*I(i+1)/I(nu)).h),V,0});
        long long count=0,ok=0,fail=0;double minp=1e300;
        while(!todo.empty()&&count<budget){
            Cell c=todo.back();todo.pop_back();count++;
            bool closed=false,opposite=false;
            try{
                auto f=focal(c.u,c.v,for_slab(c.v));
                if(f.test.l>0&&f.spd.l>0){closed=true;minp=min(minp,f.test.l);}
                else if(f.test.h<0)opposite=true;
            }catch(int e){if(e!=1){cerr<<"arithmetic invariant "<<e<<" "<<mid(c.u)<<" "<<mid(c.v)<<endl;return 3;}}
            if(closed){ok++;continue;}
            if(opposite||c.depth>=34){
                pending<<c.u.l<<" "<<c.u.h<<" "<<c.v.l<<" "<<c.v.h<<" "<<(opposite?-1:0)<<"\n";fail++;if(opposite)bad++;continue;
            }
            auto a=c,b=c;a.depth++;b.depth++;
            if((c.u.h-c.u.l)>(c.v.h-c.v.l)*1.45){a.u.h=mid(c.u);b.u.l=a.u.h;}
            else {a.v.h=mid(c.v);b.v.l=a.v.h;}
            todo.push_back(a);todo.push_back(b);
        }
        for(auto c:todo)pending<<c.u.l<<" "<<c.u.h<<" "<<c.v.l<<" "<<c.v.h<<" 0\n";
        total+=count;covered+=ok;unresolved+=fail+todo.size();
        hist<<k<<" "<<count<<" "<<ok<<" "<<fail<<" "<<todo.size()<<" "<<minp<<endl;
        if(k%(ng*8)==group)cout<<"slab "<<k<<" cumulative "<<total<<" "<<covered<<" "<<unresolved<<" "<<bad<<endl;
    }
    cout<<"complete group "<<group<<" "<<total<<" "<<covered<<" "<<unresolved<<" "<<bad<<endl;return 0;
}
