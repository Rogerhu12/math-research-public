// Continue the certified rectangles of the original physical spine using its exact finite radical factorization.
#define main original_run_main
#include "core.hpp"
#undef main
#include <deque>
#include <tuple>
struct Z{I re=0,im=0;};
Z operator+(Z a,Z b){return {a.re+b.re,a.im+b.im};}
Z operator-(Z a,Z b){return {a.re-b.re,a.im-b.im};}
Z operator*(Z a,Z b){return {a.re*b.re-a.im*b.im,a.re*b.im+a.im*b.re};}
Z operator*(I a,Z b){return {a*b.re,a*b.im};}
Z conjz(Z a){return {a.re,-a.im};}
struct Fourier{array<Z,33>x{};Z &at(int k){return x[k+16];}};
Fourier prod(Fourier a,Fourier b,int na,int nb){
    Fourier out;
    for(int i=-na;i<=na;i++)for(int j=-nb;j<=nb;j++)out.at(i+j)=out.at(i+j)+a.at(i)*b.at(j);
    return out;
}
Fourier D2,W2,D2F2,W2F2;
void algebra(){
    Fourier f,d,w;f.at(0).re=p[0];
    for(int j:{2,4}){
        I b=j==2?p[1]:p[2];f.at(j).im=-b/2;f.at(-j)=conjz(f.at(j));
        d.at(j).re=I(j)*b/2;d.at(-j)=d.at(j);
    }
    w.at(1).im=I(1)/2;w.at(-1)=conjz(w.at(1));w.at(3).im=3*p[3]/2;w.at(-3)=conjz(w.at(3));
    auto F2=prod(f,f,4,4);D2=prod(d,d,4,4);W2=prod(w,w,3,3);
    D2F2=prod(D2,F2,8,8);W2F2=prod(W2,F2,6,8);
}
Station point(double a){
    auto it=rootcache.find(a);if(it!=rootcache.end())return it->second;
    I w=a;double x=-.09,y=.09;
    auto d=[&](double q){return ratio(inputs<1>(I(q),false),w).a[1];};
    if(!(d(x).l>0&&d(y).h<0))throw 3;
    for(int i=0;i<52;i++){
        double q=(x+y)*.5;I m=d(q);
        if(m.l>0)x=q;else if(m.h<0)y=q;
        else {
            double l=max(x,q-2e-11),h=min(y,q+2e-11);
            if(d(l).l>0&&d(h).h<0){x=l;y=h;break;}
            double q0=(x+q)*.5,q1=(y+q)*.5;
            bool done=false;if(d(q0).l>0){x=q0;done=true;}if(d(q1).h<0){y=q1;done=true;}
            if(!done)break;
        }
    }
    I u(x,y);return rootcache[a]={u,ratio(inputs<0>(u,false),w).a[0]};
}
struct PolyStation{Station st;array<Z,8>A;};
map<pair<double,double>,PolyStation> bank;
const PolyStation &poly(I v){
    pair<double,double> key(v.l,v.h);auto it=bank.find(key);if(it!=bank.end())return it->second;
    I a=sq(v);a.l=max(0.,a.l);auto low=point(a.l),high=point(a.h);
    Station st={hull(low.u,high.u),I(low.S.l,high.S.h)};array<Z,9> aa{};
    for(int k=0;k<=8;k++){
        Z pk=st.S*W2F2.at(2*k)+(st.S-1)*D2F2.at(2*k)-(st.S*a)*(D2.at(2*k)+W2.at(2*k));
        auto z=sc(I(2*k)*st.u);aa[k]=pk*Z{z.c,z.s};
    }
    array<Z,8> q{};
    for(int k=0;k<8;k++)for(int j=k+1;j<=8;j++)q[k]=q[k]+I(-4*(j-k))*aa[j];
    I zero=q[0].im;I constant=I(2)*q[0].re-I(2)*q[1].re-I(4)*aa[0].re;
    if(zero.l>0||zero.h<0||constant.l>0||constant.h<0)throw 4;
    // Both zero identities were checked against the independently formed constant coefficient.
    return bank.emplace(key,PolyStation{st,q}).first->second;
}
J<2> physical_eta(I u,I v2,const PolyStation &st,const Data<2>&o){
    I x=u-st.st.u;J<2> Q(st.A[0].re);
    for(int j=1;j<=7;j++){
        int freq=2*j;auto z=sc(I(freq)*x);I a=st.A[j].re,b=st.A[j].im;
        I y=a*z.c-b*z.s;
        Q.a[0]=Q.a[0]+2*y;
        Q.a[1]=Q.a[1]+I(-2*freq)*(a*z.s+b*z.c);
        Q.a[2]=Q.a[2]-I(freq*freq)*y;
    }
    auto t=sc(x);J<2> sinx;sinx.a={t.s,t.c,-t.s/2};
    auto denom=(square(o.f)-J<2>(v2))*(square(o.d)+square(o.w));
    return sinx*rad(Q/(st.st.S*denom));
}
Proof actual_focal(I u,I V,const PolyStation &st){
    I w=sq(V),om=root(st.st.S),R=p[9];auto o=inputs<2>(u,true);
    auto m=rad(square(o.d)+square(o.w)),r=(I(1)/om)*rad(square(o.f)-J<2>(w));
    auto e=physical_eta(u,w,st,o);
    auto pu=V*(m*e)/(r*o.f),zu=(-om)*(r*m*e)/o.f;
    auto nt=(V/st.st.S)*o.d/(r*m);auto nz=(-I(1)/om)*o.d/m;
    auto a=r-R*e,b=R*nt,th=pu+om*o.gp,zz=zu+V*o.gp;
    array<I,3>D={a.a[1]-th.a[0]*b.a[0],b.a[1]+th.a[0]*a.a[0],zz.a[0]+R*nz.a[1]};
    array<I,3>DD={2*a.a[2]-2*th.a[0]*b.a[1]-th.a[1]*b.a[0]-sq(th.a[0])*a.a[0],
        2*b.a[2]+2*th.a[0]*a.a[1]+th.a[1]*a.a[0]-sq(th.a[0])*b.a[0],zz.a[1]+2*R*nz.a[2]};
    I ds=sq(D[0])+sq(D[1])+sq(D[2]),area=0;
    for(int j=0;j<3;j++)area=area+sq(D[(j+1)%3]*DD[(j+2)%3]-D[(j+2)%3]*DD[(j+1)%3]);
    I radius=I(53555)/I(100000);
    return {ds*ds*ds-sq(radius)*area,ds,area};
}

int main(int argc,char**argv){
    static_assert(numeric_limits<double>::is_iec559);
    int group=stoi(argv[1]);long long budget=stoll(argv[2]);
    double v0,v1;ifstream par("actual-bour-parameters.txt");for(I&a:p){double x;par>>x;a=I(x);}par>>v0>>v1;if(!par)return 2;
    make_table();algebra();
    for(int k=0;k<18;k++){I u(-.09+.01*k,-.08+.01*k);auto o=inputs<0>(u,false);assert(o.d.a[0].l>0&&o.f.a[0].l>0);}
    ifstream prev("previous/core-curvature-unresolved-"+to_string(group)+".txt");
    if(!prev)return 2;
    deque<Cell> todo;Cell c;int status;I orig=0;
    while(prev>>c.u.l>>c.u.h>>c.v.l>>c.v.h>>status){
        if(status<0)return 3;c.depth=0;todo.push_back(c);orig=orig+(I(c.u.h)-I(c.u.l))*(I(c.v.h)-I(c.v.l));
    }
    const size_t previous=todo.size();long long n=0,ok=0,neg=0;deque<Cell> end;
    while(!todo.empty()&&n<budget){
        auto c=todo.front();todo.pop_front();n++;
        try{
            auto &st=poly(c.v);auto f=actual_focal(c.u,c.v,st);
            if(f.test.l>0&&f.spd.l>0){ok++;continue;}
            if(f.test.h<0){c.depth=-1;end.push_back(c);neg++;continue;}
        }catch(int e){if(e!=1){cerr<<"invalid enclosure "<<e<<" "<<mid(c.u)<<" "<<mid(c.v)<<endl;return 3;}}
        if(c.depth>=35){end.push_back(c);continue;}
        auto a=c,b=c;a.depth++;b.depth++;
        if((c.u.h-c.u.l)>(c.v.h-c.v.l)*1.45){a.u.h=mid(c.u);b.u.l=a.u.h;}
        else {a.v.h=mid(c.v);b.v.l=a.v.h;}
        todo.push_back(a);todo.push_back(b);
    }
    ofstream out("world/factor-remaining-"+to_string(group)+".txt");out<<setprecision(17);I area=0;
    auto record=[&](Cell c){
        out<<c.u.l<<" "<<c.u.h<<" "<<c.v.l<<" "<<c.v.h<<" "<<(c.depth<0?-1:0)<<"\n";
        area=area+(I(c.u.h)-I(c.u.l))*(I(c.v.h)-I(c.v.l));
    };
    for(auto c:todo)record(c);for(auto c:end)record(c);
    ofstream result("world/factor-result-"+to_string(group)+".txt");
    result<<setprecision(17)<<previous<<" "<<n<<" "<<ok<<" "<<todo.size()+end.size()<<" "<<neg<<" "<<orig.h<<" "<<area.h<<endl;
    cout<<"whole Laurent factor group "<<group<<" previous "<<previous<<" tests "<<n<<" leaves "<<ok<<" remaining "<<todo.size()+end.size()<<" negative "<<neg<<" parameter area before/after "<<orig.h<<" "<<area.h<<endl;
}
