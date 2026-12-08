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
Station newroot(I a){
    const I am(mid(a));double guess=0,best=-1;
    for(int i=-52;i<=52;i++){double x=.01*i;I f=ratio(inputs<0>(I(x),false),am).a[0];if(mid(f)>best){best=mid(f);guess=x;}}
    for(double h:{.008,.016,.032,.055,.085,.12}){
        I u(guess-h,guess+h);
        if(ratio(inputs<1>(I(u.l),false),a).a[1].l<=0||ratio(inputs<1>(I(u.h),false),a).a[1].h>=0)continue;
        if(ratio(inputs<2>(u,false),a).a[2].h>=0)continue;
        for(int i=0;i<8;i++){
            I m=mid(u),d=ratio(inputs<1>(m,false),a).a[1],dd=2*ratio(inputs<2>(u,false),a).a[2];
            if(dd.h>=0)throw 1;
            I before=u;u=both(u,m-d/dd);
            if(u.h-u.l>.97*(before.h-before.l))break;
        }
        return {u,ratio(inputs<0>(u,false),a).a[0]};
    }
    throw 1;
}

const PolyStation &poly(I v){
    pair<double,double> key(v.l,v.h);auto it=bank.find(key);if(it!=bank.end())return it->second;
    I a=sq(v);a.l=max(0.,a.l);Station st=newroot(a);array<Z,9> aa{};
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
    I w=sq(V),om=root(st.st.S),R=0;auto o=inputs<2>(u,true);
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
    I radius=I(586)/I(1000);
    return {ds*ds*ds-sq(radius)*area,ds,area};
}


using V3=array<I,3>;
I dot(V3 a,V3 b){I v=0;for(int i=0;i<3;i++)v=v+a[i]*b[i];return v;}
I sum2(V3 a){return sq(a[0])+sq(a[1])+sq(a[2]);}
V3 cyl(I a,I b,I c,Pair z){return {a*z.c-b*z.s,a*z.s+b*z.c,c};}
struct Part{I a,b,z,da,db,dz,th,dt,phi,zz,phi1,zz1,speed;};
Part part(I u,I v,const PolyStation &st){
    I w=sq(v),om=root(st.st.S),R=0;auto o=inputs<2>(u,true);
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
    if(id==-1){
        I d(0);for(int i=0;i<N;i++)for(int j=i;j<N;j++){V3 y;for(int k=0;k<3;k++)y[k]=site[j].Y[k]-site[i].Y[k];d.h=max(d.h,sum2(y).h);}
        cout<<"directed initial diameter upper "<<setprecision(17)<<(root(I(d.h))+2*p[9]).h<<endl;
        ofstream record("world/whole-initial-diameter.txt");record<<setprecision(17)<<(root(I(d.h))+2*p[9]).h<<endl;
        return {};
    }
    I s=I(586)/1000,critical=4*sq(s);Result res;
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


int main(int argc,char**argv){
    int group=stoi(argv[1]),groups=stoi(argv[2]),nv=stoi(argv[3]),nu=stoi(argv[4]);
    double start,stop;ifstream f("actual-bour-parameters.txt");for(I&a:p){double x;f>>x;a=I(x);}f>>start>>stop;if(!f)return 2;
    make_table();algebra();ofstream todo("world/pending-new-spine-"+to_string(group)+".txt"),counts("world/actual-counts-"+to_string(group)+".txt");
    todo<<setprecision(17);counts<<setprecision(17);
    I low(min(start,stop)),high(max(start,stop));const I dx=2*PI/nu;
    long long tests=0,pass=0,unresolved=0,negative=0,missing=0,near=0,far=0,dot1=0,dot2=0,op=0;
    auto curvature=[&](Cell first){
        vector<Cell> stack{first};
        while(!stack.empty()){
            Cell c=stack.back();stack.pop_back();tests++;
            try{
                const auto &st=poly(c.v);auto z=actual_focal(c.u,c.v,st);
                if(z.spd.l>0&&z.test.l>0){pass++;continue;}
                if(z.test.h<0){negative++;todo<<"negative "<<c.u.l<<" "<<c.u.h<<" "<<c.v.l<<" "<<c.v.h<<"\n";continue;}
            }catch(int e){if(e!=1)throw;}
            if(c.depth>=22||tests>5000000){unresolved++;todo<<"focal "<<c.u.l<<" "<<c.u.h<<" "<<c.v.l<<" "<<c.v.h<<"\n";continue;}
            Cell a=c,b=c;a.depth++;b.depth++;
            if(c.u.h-c.u.l>(c.v.h-c.v.l)*1.6){a.u.h=mid(c.u);b.u.l=a.u.h;}else{a.v.h=mid(c.v);b.v.l=a.v.h;}
            stack.push_back(b);stack.push_back(a);
        }
    };
    if(group==0){try{sweep(I(start),4096,todo,-1);}catch(int e){cout<<"unresolved diameter "<<e<<endl;}}
    for(int k=group;k<nv;k+=groups){
        I v=hull(low+(high-low)*I(k)/nv,low+(high-low)*I(k+1)/nv);
        for(int j=0;j<nu;j++)curvature({hull(dx*j,dx*(j+1)),v,0});
        vector<pair<I,int>> slabs{{v,0}};
        while(!slabs.empty()){
            auto [z,depth]=slabs.back();slabs.pop_back();
            try{auto s=sweep(z,nu,todo,k);near+=s.near;far+=s.far;dot1+=s.left;dot2+=s.right;op+=s.open;}
            catch(int e){
                if(e!=1)throw;
                if(depth>=5){missing++;todo<<"primitive "<<k<<" "<<z.l<<" "<<z.h<<"\n";}
                else {double m=mid(z);slabs.push_back({I(m,z.h),depth+1});slabs.push_back({I(z.l,m),depth+1});}
            }
        }
        if(k%(groups*4)==group)cout<<"directed new spine "<<k<<" focal "<<tests<<" open "<<unresolved<<" missing "<<missing<<" pair open "<<op<<endl;
    }
    counts<<tests<<" "<<pass<<" "<<unresolved<<" "<<negative<<" "<<missing<<" "<<near<<" "<<far<<" "<<dot1<<" "<<dot2<<" "<<op<<endl;
    return 0;
}
