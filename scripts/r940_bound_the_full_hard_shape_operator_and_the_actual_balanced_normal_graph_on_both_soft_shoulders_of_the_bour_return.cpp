#include "factor_include.hpp"
#include <deque>
template<int K,int N>J<K> clipjet(J<N>x){static_assert(K<=N);J<K> y;for(int i=0;i<=K;i++)y.a[i]=x.a[i];return y;}
template<int K,int N>J<K> prime(J<N>x){static_assert(K<N);J<K> y;for(int i=0;i<=K;i++)y.a[i]=I(i+1)*x.a[i+1];return y;}
template<int N>J<N> any_eta(I u,I v2,const PolyStation &st,const Data<N>&o){
    I x=u-st.st.u;J<N> Q(st.A[0].re),sinx;
    for(int j=1;j<=7;j++){
        int freq=2*j,pow=1;auto c=sc(I(freq)*x);
        for(int i=0;i<=N;i++){
            auto z=rotate(c.s,c.c,i);Q.a[i]=Q.a[i]+(2*I(pow)/I(fact[i]))*(st.A[j].re*z.c-st.A[j].im*z.s);
            pow*=freq;
        }
    }
    auto sn=sc(x);for(int i=0;i<=N;i++)sinx.a[i]=rotate(sn.s,sn.c,i).s/I(fact[i]);
    auto d=(square(o.f)-J<N>(v2))*(square(o.d)+square(o.w));
    return sinx*rad(Q/(st.st.S*d));
}
struct Geometry{I h0,hs,hss,kn,kb,knd,kbd,tw,twd;I k11,k12,k22;};
Geometry physical_data(I u,I v){
    auto &p0=poly(v);I S=p0.st.S,om=root(S),R=p[9],v2=sq(v);
    auto o=inputs<3>(u,true);auto e=any_eta(u,v2,p0,o);
    auto m=rad(square(o.d)+square(o.w));auto r=(I(1)/om)*rad(square(o.f)-J<3>(v2));
    auto c=(I(1)/S)*o.f*o.d/(r*m),a=om*r/o.f,b=J<3>(v)/o.f;
    auto k1=clipjet<2>(om*a*e/o.f),k2=clipjet<2>(om*b/o.f);
    auto k3=(clipjet<2>(c)*prime<2>(e)-clipjet<2>(e)*prime<2>(c))/clipjet<2>(m)+clipjet<2>(square(b)*e/r);
    auto U=clipjet<2>(o.f*o.gp),V=clipjet<2>(m);
    auto J1=k1*U+k2*V,J2=k2*U+k3*V;
    auto A=U-R*J1,B=V-R*J2,sp2=square(A)+square(B),sp=rad(sp2);
    auto alpha=clipjet<2>((-I(1))*o.d*o.gp/m);
    auto cross=clipjet<1>(A)*prime<1>(B)-clipjet<1>(B)*prime<1>(A)+clipjet<1>(alpha*sp2);
    auto kn=(-I(1))*(A*J1+B*J2)/sp2;auto kb=(-I(1))*cross/clipjet<1>(sp*sp2);
    auto tw=(B*J1-A*J2)/sp2;
    auto coef=J<2>(R)-sq(R)*(square(B)*k1-I(2)*A*B*k2+square(A)*k3)/sp2;
    auto hs=prime<1>(coef)/clipjet<1>(sp);
    return {coef.a[0],hs.a[0],hs.a[1]/sp.a[0],kn.a[0],kb.a[0],kn.a[1]/sp.a[0],kb.a[1]/sp.a[0],tw.a[0],tw.a[1]/sp.a[0],k1.a[0],k2.a[0],k3.a[0]};
}
I positive(I x){return {max(0.,x.l),max(0.,x.h)};}
I clamp(I x){return {clamp(x.l,0.,1.),clamp(x.h,0.,1.)};}
struct Smooth{I x0,x1,x2;};
Smooth shape_at(I x){
    // The standardized clipped quintic and its two primitives are monotone.
    auto value=[](double z){
        I t=z;
        if(z<=0)return Smooth{0,0,0};
        if(z>=1){I d=t-1;return Smooth{1,I(.5)+d,I(1)/7+d/2+sq(d)/2};}
        I p=sq(t)*t,e=p*sq(t);
        return Smooth{p*(10+t*(-15+6*t)),p*t*(I(2.5)+t*(-3+t)),e*(I(.5)+t*(I(-.5)+t/7))};
    };
    auto a=value(x.l),b=value(x.h);
    return {I(max(0.,a.x0.l),min(1.,b.x0.h)),I(max(0.,a.x1.l),b.x1.h),I(max(0.,a.x2.l),b.x2.h)};
}
Smooth tail(I q){
    const I a=I(8)/100000,W=I(62)/100,eta=I(55)/1000,span=W-2*a,m0=3*a/2,m1=hull(I(0),2*a*m0),J2=2*a*m0-m1;
    I Q=q.l>=0?q:-q;I x=clamp((Q-2*a)/span);
    I b=I(1)/root(I(2))-eta/2,b2=1-eta-b,a1=(b+eta)/2,a2=(b+1)/2;
    I A=(J2/span+a2*m0)/(b*(a1-a2)),B=(-m0-A*b)/b2;
    auto s0=shape_at(x/eta),s1=shape_at((x-b)/eta),s2=shape_at((x-(1-eta))/eta);
    I val=J2+span*x*m0+span*sq(eta)*(A*(s0.x2-s1.x2)+B*(s1.x2-s2.x2));
    I first=m0+eta*(A*(s0.x1-s1.x1)+B*(s1.x1-s2.x1));
    I second=(A*(s0.x0-s1.x0)+B*(s1.x0-s2.x0))/span;
    return {val,q.l>=0?first:-first,second};
}
const I target=I(267015)/1000000,spine=I(53555)/100000;
bool hard(Geometry &f){
    for(int i:{-1,1}){
        I a=1+I(i)*target*f.k11,b=1+I(i)*target*f.k22;
        if(a.l<=0||(a*b-sq(target*f.k12)).l<=0)return false;
    }
    return true;
}
struct Profile{I x;Smooth J;Pair trig;};
bool surface(Geometry &f,Profile q){
    const I R=p[9],J=q.J.x0,Jw=q.J.x1,Jww=q.J.x2,co=q.trig.c,si=q.trig.s;
    I A=R+f.h0*J,y=f.h0*Jw,z=f.hs*J-f.tw*y;
    I kw=f.kn*co+f.kb*si,kp=-f.kn*si+f.kb*co;
    // The previously proved physical curvature bound is independent of the chosen normal-plane direction.
    kw=both(kw,hull(-I(1)/spine,I(1)/spine));
    I E=1-A*kw,p=z/E,q0=y/A,dd=1+sq(p)+sq(q0),c=I(1)/root(dd);
    if(min((A*c).l,((spine-A)*c).l)<=target.h)return false;
    I y2=f.h0*Jww,zq=f.hs*Jw-f.tw*y2,z2=f.hss*J-(2*f.tw*f.hs+f.twd*f.h0)*Jw+sq(f.tw)*y2;
    I dkw=f.knd*co+f.kbd*si-f.tw*kp;
    I de=-z*kw-A*dkw;
    I A11=(z2+E*kw-p*(de-z*kw)-q0*E*kp)*c;
    I A12=(zq+p*(y*kw+A*kp)-q0*z)*c;
    I A22=(y2-A-2*q0*y)*c;
    I E11=sq(E)+sq(z),E12=z*y,E22=sq(A)+sq(y);
    for(int i:{-1,1}){
        I r=I(i)*target,k=E11+r*A11,l=E22+r*A22,m=E12+r*A12;
        if(k.l<=0||l.l<=0||(k*l-sq(m)).l<=0)return false;
    }
    return true;
}
map<pair<double,double>,Profile> pc;
Profile prof(I q){auto id=make_pair(q.l,q.h);auto it=pc.find(id);if(it!=pc.end())return it->second;
    return pc[id]={q,tail(q),sc(q)};}
struct Node{I u,v,q;int depth;};
int main(int argc,char**argv){
    static_assert(numeric_limits<double>::is_iec559);
    int group=stoi(argv[1]),groups=stoi(argv[2]),nv=stoi(argv[3]),nu=stoi(argv[4]),nw=stoi(argv[5]);
    long long budget=stoll(argv[6]);
    double v0,v1;ifstream src("actual-bour-parameters.txt");for(I&a:p){double x;src>>x;a=I(x);}src>>v0>>v1;if(v0>v1)swap(v0,v1);
    make_table();algebra();
    ofstream stats("world/outer-shoulder-counts-"+to_string(group)+".txt"),holes("world/outer-shoulder-open-"+to_string(group)+".txt");
    holes<<setprecision(17);
    for(int k=group;k<nv;k+=groups){
        I V=hull(I(v0)+(I(v1)-I(v0))*I(k)/I(nv),I(v0)+(I(v1)-I(v0))*I(k+1)/I(nv));
        deque<Node> todo;
        I a=I(16)/100000,W=I(62)/100;
        for(int j=0;j<nu;j++){
            I u=hull((2*PI*I(j)/I(nu)),(2*PI*I(j+1)/I(nu)));
            // q=[0,0] denotes a complete unaltered hard patch, whose shape is independent of screw time s.
            todo.push_back({u,V,I(0),0});
            for(int i=0;i<nw;i++){
                I q=hull(a+(W-a)*I(i)/I(nw),a+(W-a)*I(i+1)/I(nw));
                todo.push_back({u,V,q,0});todo.push_back({u,V,-q,0});
            }
        }
        long long n=0,yeshard=0,yessoft=0;
        map<tuple<double,double,double,double>,Geometry> geom;
        while(!todo.empty()&&n<budget){
            Node c=todo.front();todo.pop_front();n++;
            try{
                auto key=make_tuple(c.u.l,c.u.h,c.v.l,c.v.h);auto it=geom.find(key);
                if(it==geom.end())it=geom.emplace(key,physical_data(c.u,c.v)).first;
                if(c.q.l==0&&c.q.h==0){if(hard(it->second)){yeshard++;continue;}}
                else if(surface(it->second,prof(c.q))){yessoft++;continue;}
            }catch(int e){if(e!=1){cerr<<"invalid physical frame "<<e<<" "<<mid(c.u)<<" "<<mid(c.v)<<" "<<mid(c.q)<<endl;return 3;}}
            auto a=c,b=c;a.depth++;b.depth++;
            double du=c.u.h-c.u.l,dv=(c.v.h-c.v.l)*1.6,dq=(c.q.h-c.q.l)*.11;
            if(du>=dv&&du>=dq){a.u.h=mid(c.u);b.u.l=a.u.h;}
            else if(dv>=dq){a.v.h=mid(c.v);b.v.l=a.v.h;}
            else {a.q.h=mid(c.q);b.q.l=a.q.h;}
            todo.push_back(a);todo.push_back(b);
        }
        long long hardleft=0;
        for(auto c:todo){hardleft+=c.q.l==0&&c.q.h==0;holes<<c.u.l<<" "<<c.u.h<<" "<<c.v.l<<" "<<c.v.h<<" "<<c.q.l<<" "<<c.q.h<<"\n";}
        stats<<k<<" "<<n<<" "<<yeshard<<" "<<yessoft<<" "<<hardleft<<" "<<todo.size()-hardleft<<endl;
        if(k%(groups*4)==group)cout<<"full shoulders slab "<<k<<" "<<n<<" "<<yeshard<<" "<<yessoft<<" "<<hardleft<<" "<<todo.size()-hardleft<<endl;
    }
    return 0;
}
