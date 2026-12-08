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

struct Record{int id,i,j,n;I v;};
struct Bank{vector<Site> sites;vector<I> arc;};
Bank bank_sites(I V,int N,bool points=false){
    auto &st=poly(V);vector<Site> site(N);vector<Part> curve(N);I dx=2*PI/N;
    vector<I> pp(N/2+1),zz(N/2+1),arc(N+1);
    for(int i=0;i<N;i++){
        I x=hull(dx*i,dx*(i+1));auto b=part(x,V,st);curve[i]=b;arc[i+1]=arc[i]+dx*I(b.speed.h);
        if(i<N/2){auto mid=part(dx*(I(i)+.5),V,st);I ep=sq(dx)*(I(b.phi1.h)-b.phi1.l)/8,ez=sq(dx)*(I(b.zz1.h)-b.zz1.l)/8;
            pp[i+1]=pp[i]+dx*mid.phi+sym(ep.h);zz[i+1]=zz[i]+dx*mid.zz+sym(ez.h);}
    }
    for(int i=0;i<N;i++){
        auto b=points?part(dx*i,V,st):curve[i];I x=points?I(0):I(0,dx.h);
        I phi=(i<N/2?pp[i]:pp[N/2]-pp[i-N/2])+x*b.phi,z=(i<N/2?zz[i]:zz[N/2]-zz[i-N/2])+x*b.zz;
        auto tr=sc(phi+b.th);site[i]={cyl(b.a,b.b,z+b.z,tr),cyl(b.da,b.db,b.dz,tr),b.speed};
    }
    return {site,arc};
}
int criterion(const Bank& b,int i,int j){
    int n=b.sites.size();I s=I(586)/1000;auto &a=b.arc;
    if(min((a[j+1]-a[i]).h,(a[n]-a[j]+a[i+1]).h)<(PI*s).l)return 1;
    V3 d;for(int k=0;k<3;k++)d[k]=b.sites[j].Y[k]-b.sites[i].Y[k];
    if(sum2(d).l>(4*sq(s)).h)return 2;
    for(int l:{i,j}){I q=dot(d,b.sites[l].T);if(q.l>0||q.h<0)return 3;}
    return 0;
}
V3 cross3(V3 a,V3 b){V3 c;for(int j=0;j<3;j++)c[j]=a[(j+1)%3]*b[(j+2)%3]-a[(j+2)%3]*b[(j+1)%3];return c;}
void endpoints(double v,int seq){
    int N=1536;auto &st=poly(I(v));auto bank=bank_sites(I(v),N,true);I dx=2*PI/N;
    ofstream out("world/registered-end-"+to_string(seq)+".txt");out<<setprecision(17);
    vector<I> pp(N/2+1);for(int i=0;i<N/2;i++){
        auto b=part(hull(dx*i,dx*(i+1)),I(v),st);auto m=part(dx*(I(i)+.5),I(v),st);
        I e=sq(dx)*(I(b.phi1.h)-b.phi1.l)/8;pp[i+1]=pp[i]+dx*m.phi+sym(e.h);
    }
    for(int l=0;l<64;l++){
        int i=l*N/64;I u=dx*i;auto b=part(u,I(v),st);I angle=(i<N/2?pp[i]:pp[N/2]-pp[i-N/2])+b.th;
        auto o=inputs<2>(u,true);I om=root(st.st.S),m=root(sq(o.d.a[0])+sq(o.w.a[0])),r=I(1)/om*root(sq(o.f.a[0])-sq(I(v)));
        auto eta=physical_eta(u,sq(I(v)),st,o).a[0];V3 n=cyl(-eta,I(v)*o.d.a[0]/(st.st.S*r*m),-o.d.a[0]/(om*m),sc(angle));V3 t=bank.sites[i].T;
        I speed=root(sum2(t));for(I&v:t)v=v/speed;auto bvec=cross3(t,n);
        for(int j=0;j<16;j++){
            auto sw=sc(2*PI*I(j)/16);for(int k=0;k<3;k++){
                I x=bank.sites[i].Y[k]+p[9]*(sw.c*n[k]+sw.s*bvec[k]);out<<x.l<<" "<<x.h<<" ";
            }out<<"\n";
        }
    }
}
int main(){
    double start,stop;ifstream f("actual-bour-parameters.txt");for(I&v:p){double d;f>>d;v=d;}f>>start>>stop;if(!f)return 2;
    make_table();algebra();endpoints(start,0);endpoints(stop,1);
    ifstream file("pending.txt");map<pair<double,double>,vector<Record>> slabs;Record r;
    while(file>>r.id>>r.i>>r.j>>r.n>>r.v.l>>r.v.h)slabs[{r.v.l,r.v.h}].push_back(r);
    ofstream holes("world/remaining-continuous-pair-boxes.txt"),res("world/pair-continuation-counts.txt");holes<<setprecision(17);
    int boxes=0;long long test=0,done[4]{};
    for(auto &entry:slabs){auto base=entry.first;boxes+=entry.second.size();
        for(int sv=0;sv<4;sv++){
            I v=hull(I(base.first)+(I(base.second)-base.first)*I(sv)/4,I(base.first)+(I(base.second)-base.first)*I(sv+1)/4);
            int fact=4,N=entry.second.front().n*fact;auto bank=bank_sites(v,N);
            for(auto &r:entry.second)for(int i=fact*r.i;i<fact*(r.i+1);i++)for(int j=fact*r.j;j<fact*(r.j+1);j++){
                int k=criterion(bank,i,j);done[k]++;test++;
                if(!k)holes<<r.id<<" "<<i<<" "<<j<<" "<<N<<" "<<v.l<<" "<<v.h<<"\n";
            }
        }
    }
    res<<boxes<<" "<<test;for(auto z:done)res<<" "<<z;res<<endl;
    cout<<"unoffset true 559 pair continuation "<<boxes<<" "<<test<<" open "<<done[0]<<" near "<<done[1]<<" far "<<done[2]<<" tangent "<<done[3]<<endl;
}
