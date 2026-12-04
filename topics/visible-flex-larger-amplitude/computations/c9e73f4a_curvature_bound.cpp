// Complete interval test for both signs of the actual second fundamental form.
// Build with -O2 -std=c++17 -ffp-contract=off; all inputs are outward intervals.
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
struct H{
    double a,b;
    H(double x=0):a(x),b(x){if(!isfinite(x))throw domain_error("nonfinite point");}
    H(double p,double q):a(p),b(q){if(!(isfinite(p)&&isfinite(q)&&p<=q))throw domain_error("invalid interval");}
};
double down(double x){return nextafter(x,-INFINITY);}
double up(double x){return nextafter(x,INFINITY);}
H operator+(H x,H y){return H(down(x.a+y.a),up(x.b+y.b));}
H operator-(H x){return H(-x.b,-x.a);}
H operator-(H x,H y){return x+(-y);}
H operator*(H x,H y){
    double p=x.a*y.a,q=x.a*y.b,r=x.b*y.a,s=x.b*y.b;
    return H(down(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));
}
H operator/(H x,H y){
    if(y.a<=0)throw runtime_error("nonpositive denominator");
    return x*H(down(1/y.b),up(1/y.a));
}
H sq(H x){double a=x.a*x.a,b=x.b*x.b;return H(x.a<=0&&x.b>=0?0:down(min(a,b)),up(max(a,b)));}
H root(H x){if(x.a<0)throw runtime_error("sqrt");return H(down(sqrt(x.a)),up(sqrt(x.b)));}
H clip(H x,double l,double h){return H(clamp(x.a,l,h),clamp(x.b,l,h));}
H hull(H x,H y){return H(min(x.a,y.a),max(x.b,y.b));}
H powh(H x,int n){H r(1);while(n-->0)r=r*x;return r;}
H frac(int x,int y){return H(x)/H(y);}
H pi(3.141592653589793,3.1415926535897936);
H rem(-2e-19,2e-19);
pair<H,H> sc(H x){
    if(x.a<-.42||x.b>.42)throw runtime_error("trig reduction");
    H p(1),q(1),y=-sq(x);
    for(int k=9;k>=1;--k){p=1+y*p/((2*k)*(2*k+1));q=1+y*q/((2*k)*(2*k-1));}
    return {x*p+rem,q+rem};
}
H thpos(H x){
    x=clip(x,0,INFINITY);
    if(x.b>6)throw runtime_error("tanh reduction");
    H y=-x/16,p(1);
    for(int k=18;k>=1;--k)p=1+y*p/k;
    p=p+rem;for(int i=0;i<5;++i)p=sq(p);
    return clip((1-p)/(1+p),0,1);
}
struct J{
    H w[4][4]{};
    J(H x=H()){w[0][0]=x;}
};
J operator+(const J& x,const J& y){J r;for(int i=0;i<=3;i++)for(int j=0;j+i<=3;j++)r.w[i][j]=x.w[i][j]+y.w[i][j];return r;}
J operator*(const J& x,H y){J r;for(int i=0;i<=3;i++)for(int j=0;j+i<=3;j++)r.w[i][j]=x.w[i][j]*y;return r;}
J operator*(const J& x,const J& y){J r;for(int i=0;i<=3;i++)for(int j=0;i+j<=3;j++)for(int a=0;a<=i;a++)for(int b=0;b<=j;b++)r.w[i][j]=r.w[i][j]+x.w[a][b]*y.w[i-a][j-b];return r;}
J chain(J x,H f,H d,H d2,H d3){x.w[0][0]=H(0);J x2=x*x;return J(f)+x*d+x2*(d2/2)+(x2*x)*(d3/6);}
struct D{H x,s,u;};
D operator+(D a,D b){return {a.x+b.x,a.s+b.s,a.u+b.u};}
D operator-(D a,D b){return {a.x-b.x,a.s-b.s,a.u-b.u};}
D operator*(D a,D b){return {a.x*b.x,a.x*b.s+a.s*b.x,a.x*b.u+a.u*b.x};}
D posroot(D a){H x=root(a.x);return {x,a.s/(2*x),a.u/(2*x)};}
using V=array<D,3>;
D dot(const V& a,const V& b){D d{};for(int i=0;i<3;i++)d=d+a[i]*b[i];return d;}
V cross(const V& a,const V& b){V v;for(int i=0;i<3;i++){int j=(i+1)%3,k=(i+2)%3;v[i]=a[j]*b[k]-a[k]*b[j];}return v;}
H input(istream& f){double a,b;f>>a>>b;if(!f||!isfinite(a)||!isfinite(b)||a>b)throw runtime_error("packet");return H(a,b);}
struct Poly{array<H,4> p;};
using Table=array<vector<Poly>,4>;
struct Piece{H l,r,width;bool roll;Table tab;};
int K,M,N;
array<H,7> cap;
vector<Piece> pcs;
using Trig=vector<array<H,2>>;
vector<Trig> trig;
H poly(const Poly& P,H t,int i){
    const auto& p=P.p;
    if(i==0)return p[0]+t*(p[1]+t*(p[2]+t*p[3]));
    if(i==1)return p[1]+t*(2*p[2]+3*t*p[3]);
    if(i==2)return p[2]+3*t*p[3];
    return p[3];
}
array<J,3> jets(const Piece& p,int a,H s,H v){
    H delta=(v-(a+.5)) * (pi/(2*N));
    vector<array<H,4>> cs(K+1),sn(K+1);
    for(int k=0;k<=K;k++){
        auto [sa,ca]=sc(delta*k);H c=trig[a][k][0]*ca-trig[a][k][1]*sa,q=trig[a][k][1]*ca+trig[a][k][0]*sa;
        cs[k]={c,-q*k,-c*(k*k)/2,q*(k*k*k)/6};sn[k]={q,c*k,-q*(k*k)/2,-c*(k*k*k)/6};
    }
    array<J,4> X;
    for(int h=0;h<4;h++)for(size_t k=0;k<p.tab[h].size();k++){
        const Poly& pp=p.tab[h][k];
        const auto& red=(h==1?sn:cs)[h==3?2*k:k];
        for(int i=0;i<=3;i++){
            H C=poly(pp,s,i);
            for(int j=0;i+j<=3;j++)X[h].w[i][j]=X[h].w[i][j]+C*red[j];
        }
    }
    if(p.roll){
        H L=cap[0],rho=cap[1],eta=cap[2],d=cap[3],c=cap[4],w=cap[5],stop=cap[6];
        J ss(L*(1-p.l-p.width*s));ss.w[1][0]=-L*p.width;H xl=ss.w[0][0],start=rho/8;
        H th=thpos((xl-start)/stop),se=clip(1-sq(th),0,1);
        H rd3=(-2*se*(1-3*sq(th)))/sq(stop);
        if(xl.a<=start.b)rd3=hull(rd3,H(0));
        J dev=chain(ss,rho+H(min(xl.a,start.a),min(xl.b,start.b))+stop*th,se,-2*th*se/stop,rd3);
        H scale=w*.75,v0=(xl-w*.25)/scale,z=clip(v0,0,1),zp=1-z;
        H Sp=30*sq(z)*sq(zp),Spp=60*z*zp*(1-2*z),Sppp=60*(1-6*z+6*sq(z));
        if(v0.a<=0||v0.b>=1)Sppp=hull(Sppp,H(0));
        H smooth=clip(powh(z,3)*(10+z*(-15+6*z)),0,1);
        J taper=chain(ss,1-smooth,-Sp/scale,-Spp/sq(scale),-Sppp/powh(scale,3));
        J cosu;for(int j=0;j<=3;j++)cosu.w[0][j]=cs[1][j];
        J terr=dev*cosu;H zarg=terr.w[0][0],v1=clip((zarg-eta)/d,0,1),outer=clip(zarg-eta-d,0,INFINITY);
        H o0=c*d/2;
        H turn=c*d*clip(powh(v1,4)*(2.5+v1*(-3+v1)),0,.5)+c*outer;
        H tp=c*clip(powh(v1,3)*(10+v1*(-15+6*v1)),0,1);
        H tpp=c*30*sq(v1)*sq(1-v1)/d;
        auto [sinv,cosv]=sc(turn);auto [sin0,cos0]=sc(o0);auto [sin1,cos1]=sc(o0+c*outer);
        // First two Taylor moments of the transition; the remainder bounds
        // apply to its actual integral and the positive degree-39 Gauss rule.
        H jx=-c*sq(d)*powh(v1,5)*(.5+v1*(-.5+v1/7));
        H jz=-sq(c)*powh(d,3)*powh(v1,9)*(frac(25,36)+v1*(-1.5+v1*(frac(14,11)+v1*(-.5+v1/13))))/2;
        H jxerr(0,(d*powh(o0,3)/6).b),jzerr(0,(d*powh(o0,4)/24).b);
        H pad(-1e-14,1e-14);
        jx=jx+jxerr+pad+(cos1-cos0)/c;
        jz=jz+jzerr+pad+(sin1-sin0)/c-outer;
        J f=chain(terr,jx,-sinv,-cosv*tp,sinv*sq(tp)-cosv*tpp);
        J g=chain(terr,jz,cosv-1,-sinv*tp,-cosv*sq(tp)-sinv*tpp);
        X[0]=X[0]+taper*f;X[2]=X[2]+taper*g;
    }
    return {X[0]*X[3],X[1]*X[3],X[2]*X[3]};
}
double fact(int n){return n<2?1:n==2?2:6;}
V diff(const array<J,3>& x,int i,int j){V v;for(int h=0;h<3;h++){auto& a=x[h].w;v[h]={a[i][j]*(fact(i)*fact(j)),a[i+1][j]*(fact(i+1)*fact(j)),a[i][j+1]*(fact(i)*fact(j+1))};}return v;}
array<D,5> conditions(const array<J,3>& x){
    V S=diff(x,1,0),T=diff(x,0,1),SS=diff(x,2,0),ST=diff(x,1,1),TT=diff(x,0,2),n=cross(T,S);
    D norm=dot(n,n);norm.x=sq(n[0].x)+sq(n[1].x)+sq(n[2].x);
    if(norm.x.a<=0)throw domain_error("wide norm");
    D k=posroot(norm)*D{frac(389666,100000),H(0),H(0)};
    D E=k*dot(S,S),F=k*dot(S,T),G=k*dot(T,T),e=dot(n,SS),f=dot(n,ST),g=dot(n,TT);
    V X=diff(x,0,0);D radius2{sq(frac(2566299,2000000)),H(0),H(0)};
    array<D,5> rows={E+e,(E+e)*(G+g)-(F+f)*(F+f),E-e,(E-e)*(G-g)-(F-f)*(F-f),radius2-dot(X,X)};
    for(const D& r:rows)for(H h:{r.x,r.s,r.u})
        if(!(isfinite(h.a)&&isfinite(h.b)&&h.a<=h.b))throw domain_error("nonfinite criterion");
    return rows;
}
struct Stats{long tested=0,passed=0;int deep=0;double worst=INFINITY;};
bool check(const Piece& p,int a,double sl,double sh,double ul,double uh,int d,Stats& stat){
    stat.tested++;stat.deep=max(stat.deep,d);
    double sm=(sl+sh)*.5,um=(ul+uh)*.5;
    try{
        auto b=conditions(jets(p,a,H(sl,sh),H(ul,uh)));double bound=INFINITY;
        for(D e:b)bound=min(bound,e.x.a);
        if(bound<=0){
            auto mid=conditions(jets(p,a,H(sm),H(um)));bound=INFINITY;
            H ds(sl-sm,sh-sm),du=H(ul-um,uh-um)*pi/(2*N);
            for(int i=0;i<5;i++)bound=min(bound,max(b[i].x.a,(mid[i].x+b[i].s*ds+b[i].u*du).a));
        }
        if(bound>0){stat.passed++;stat.worst=min(stat.worst,bound);return true;}
    }catch(const domain_error&){}
    if(d>=23){cerr<<"unresolved "<<setprecision(17)<<p.l.a<<" "<<a<<" "<<sl<<" "<<sh<<" "<<ul<<" "<<uh<<"\n";return false;}
    // Compare longitudes in units of one angular tile and radial coordinates
    // in units of this spline piece. All child boxes cover their closed parent.
    if(sh-sl>=uh-ul)return check(p,a,sl,sm,ul,uh,d+1,stat)&&check(p,a,sm,sh,ul,uh,d+1,stat);
    return check(p,a,sl,sh,ul,um,d+1,stat)&&check(p,a,sl,sh,um,uh,d+1,stat);
}
int main(int argc,char**argv){try{
    if(argc<2)return 2;ifstream f(argv[1]);int P;f>>P>>K>>M>>N;
    if(K!=26||M!=11||N!=64||P<35||P>100)return 2;
    for(auto& x:cap)x=input(f);
    for(int i=0;i<P;i++){Piece p;p.l=input(f);p.r=input(f);p.width=input(f);f>>p.roll;
        for(int h=0;h<4;h++)p.tab[h].resize(h==3?M+1:K+1);
        for(int deg=0;deg<=3;deg++)for(int h=0;h<3;h++)for(auto& q:p.tab[h])q.p[deg]=input(f);
        for(int deg=0;deg<=3;deg++)for(auto& q:p.tab[3])q.p[deg]=input(f);
        pcs.push_back(p);
    }
    trig.assign(N,Trig(K+1));for(auto& t:trig)for(auto& v:t)for(auto& h:v)h=input(f);
    int start=argc>2?stoi(argv[2]):0,end=argc>3?stoi(argv[3]):P;
    if(start<0||end>P||start>=end)return 2;
    bool all=true;for(int i=start;i<end;i++){
        Stats stats;bool ok=true;for(int a=0;a<N&&ok;a++)ok=check(pcs[i],a,0,1,a,a+1,0,stats);
        cout<<i<<" "<<setprecision(17)<<pcs[i].l.a<<" "<<pcs[i].r.b<<" "<<ok<<" "<<stats.tested<<" "<<stats.passed<<" "<<stats.deep<<" "<<stats.worst<<"\n"<<flush;
        all&=ok;
    }return all?0:1;
}catch(const exception& e){cerr<<e.what()<<"\n";return 2;}}
