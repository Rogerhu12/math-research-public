// Complete two-sided metric comparison for an intact Cartesian world and material chart.
#define VISIBLE_CARTESIAN_ENTRY load_cartesian_world
#include "c9e73f4a_cartesian_bound.cpp"
#include <map>
struct GCell{
    int block;
    H l,w,off,ratio;
    array<vector<Mode>,9> p;
};
struct Profile{H l,r,w;array<vector<Mode>,2> f;};
vector<GCell> gram_cells;
vector<Profile> refs;
array<array<H,7>,256> arc_tables;
H mer_scale,epsGram;
int factor_int(int n){int v=1;for(int j=2;j<=n;j++)v*=j;return v;}
J negative(const J& a){J z;for(int i=0;i<=3;i++)for(int j=0;i+j<=3;j++)z.w[i][j]=-a.w[i][j];return z;}
J subtract(const J&a,const J&b){return a+negative(b);}
J scale_s(J x,H scale){
    H p(1);for(int i=1;i<=3;i++){p=p*scale;for(int j=0;j+i<=3;j++)x.w[i][j]=x.w[i][j]*p;}
    return x;
}
J derivative(const J& x,bool angular,H w){
    J r;for(int i=0;i<=2;i++)for(int j=0;i+j<=2;j++)
        r.w[i][j]=angular?x.w[i][j+1]*H(j+1):x.w[i+1][j]*H(i+1)/w;
    return r;
}
void check_interval(H x){if(!(isfinite(x.a)&&isfinite(x.b)&&x.a<=x.b))throw domain_error("nonfinite or reversed enclosure");}
void check_jet(const J& x,int order){for(int i=0;i<=order;i++)for(int j=0;j+i<=order;j++)check_interval(x.w[i][j]);}
double magnitude(H x){check_interval(x);return max(abs(x.a),abs(x.b));}
void gram_packet(const char* name){
    ifstream f(name);string tag;int p,n,ng;f>>tag>>p>>n>>ng;
    if(!f||tag!="VISIBLEGRAM1"||p!=(int)data7.size()||n<100||n>4000||ng!=N)throw runtime_error("incompatible material file");
    mer_scale=input(f);
    for(const auto& e:data7){H a=input(f),b=input(f);
        if(a.a!=e.base.l.a||a.b!=e.base.l.b||b.a!=e.base.r.a||b.b!=e.base.r.b)throw runtime_error("Cartesian radial source mismatch");
    }
    for(auto& a:arc_tables)for(auto& v:a)v=input(f);
    int nq;f>>nq;if(nq<1||nq>500)throw runtime_error("radial reference size");
    for(int j=0;j<nq;j++){
        Profile q;q.l=input(f);q.r=input(f);q.w=input(f);
        for(auto& a:q.f){a=modes_in(f);if(a.size()!=1||a[0].k!=0)throw runtime_error("reference polynomial expected");}
        refs.push_back(q);
    }
    for(int i=0;i<n;i++){
        GCell z;f>>z.block;z.l=input(f);z.w=input(f);z.off=input(f);z.ratio=input(f);
        if(!f||z.block<0||z.block>=p||z.w.a<=0||z.ratio.a<=0)throw runtime_error("corrupt joint piece");
        for(auto& q:z.p)q=modes_in(f);gram_cells.push_back(z);
    }
    if(!f||f>>tag)throw runtime_error("invalid material trailing data");
}
using JetBasis=array<array<H,4>,2>;
struct Angle{
    array<JetBasis,129> k;
    Angle(int a,H u){
        H d=(u-H(a+.5))*(pi/H(2*N));
        for(int i=0;i<=KM;i++){
            auto [z,w]=sc(d*H(i));H c=trig[a][i][0]*w-trig[a][i][1]*z,s=trig[a][i][1]*w+trig[a][i][0]*z;
            k[i][0]={c,-s*i,-c*(i*i)/2,s*(i*i*i)/6};k[i][1]={s,c*i,-s*(i*i)/2,-c*(i*i*i)/6};
        }
    }
};
H polynomial(const vector<H>& p,H z,int d){
    H v(0);for(int k=(int)p.size()-1;k>=d;k--)v=v*z+p[k]*choose_small(k,d);
    return v;
}
J form(const vector<Mode>& m,const Angle& a,H s,bool odd){
    J x;for(const auto& term:m)for(int i=0;i<=3&&i<(int)term.q.size();i++){
        H val=polynomial(term.q,s,i);
        for(int j=0;j+i<=3;j++)x.w[i][j]=x.w[i][j]+val*a.k[term.k][odd][j];
    }
    return x;
}
J arccorrection(int a,H u){
    H dx=(u-H(a+.5))*pi/H(2*N);J ans;
    for(int j=0;j<=3;j++){
        H c=arc_tables[a][6]/H(factor_int(6-j));
        for(int d=5;d>=j;d--)c=c*dx+arc_tables[a][d]/H(factor_int(d-j));
        ans.w[0][j]=c/H(factor_int(j));
    }
    return ans;
}
array<J,2> fixed_metric(J v){
    H w=v.w[0][0];if(w.b<0||w.a>1)throw runtime_error("latitude outside certified global chart");
    w=clip(w,0.,1.);bool have=false;array<array<H,3>,2> coef;
    for(const auto& r:refs){
        if(w.b<r.l.a||w.a>r.r.b)continue;
        H q=clip((H(max(w.a,r.l.a),min(w.b,r.r.b))-r.l)/r.w,0.,1.);
        for(int j=0;j<2;j++)for(int d=0;d<=2;d++){
            H v=polynomial(r.f[j][0].q,q,d)*H(factor_int(d))/powh(r.w,d);
            coef[j][d]=have?hull(coef[j][d],v):v;
        }
        have=true;
    }
    if(!have)throw runtime_error("missing metric piece");
    array<J,2> out;for(int j=0;j<2;j++)out[j]=chain(v,coef[j][0],coef[j][1],coef[j][2],H(0));
    return out;
}
struct Sample{array<J,3> I,T;array<J,4> row;array<J,2> P;};
Sample at_gram(const GCell& p,int a,H s,H u){
    const Block& b=data7[p.block];H phys=p.off+p.ratio*s;
    auto X=body(b,a,phys,u);for(auto& q:X)q=scale_s(q,p.ratio);
    Angle phi(a,u);array<J,9> h;
    for(int j=0;j<9;j++)h[j]=form(p.p[j],phi,s,j==1||j==3||j==6);
    J t(p.l+p.w*s);t.w[1][0]=p.w;J angle(u*pi/H(2*N));angle.w[0][1]=H(1);
    J v=t+h[0]+h[2]*h[4]+h[5]*h[7];
    J q=angle+h[1]+h[3]*h[4]+h[6]*h[7];
    if(!p.p[8].empty()){
        J dx=scale_s(fourier(b.cartesian[0],a,phys,u,false),p.ratio);
        v=v+h[8]*subtract(subtract(X[0],dx)*(H(1)/mer_scale),t);
        q=q+h[8]*arccorrection(a,u);
    }
    auto m=fixed_metric(v);array<J,2> V={derivative(v,false,p.w),derivative(v,true,p.w)};
    array<J,2> U={derivative(q,false,p.w),derivative(q,true,p.w)};
    array<array<J,3>,2> D;
    for(int i=0;i<2;i++)for(int j=0;j<3;j++)D[i][j]=derivative(X[j],i,p.w);
    Sample z;z.P={v,q};array<array<J,3>,2> Q;int k=0;
    for(int i=0;i<2;i++)for(int j=i;j<2;j++){
        for(int d=0;d<3;d++)z.I[k]=z.I[k]+D[i][d]*D[j][d];
        z.T[k]=(m[1]*V[i])*(m[1]*V[j])+(m[0]*U[i])*(m[0]*U[j]);
        Q[0][k]=subtract(z.T[k]*(H(1)+epsGram),z.I[k]);
        Q[1][k]=subtract(z.I[k],z.T[k]*(H(1)-epsGram));k++;
    }
    for(int i=0;i<2;i++){z.row[2*i]=Q[i][0];z.row[2*i+1]=subtract(Q[i][0]*Q[i][2],Q[i][1]*Q[i][1]);}
    return z;
}
H middle_box(const J& mid,const J& wide,H ds,H du){
    H linear=mid.w[0][0]+mid.w[1][0]*ds+mid.w[0][1]*du;
    return linear+wide.w[2][0]*sq(ds)+wide.w[1][1]*ds*du+wide.w[0][2]*sq(du);
}
struct Count{long count=0,leaf=0;int deep=0;double low=INFINITY;};
bool verify(const GCell& p,int piece,int a,double l,double r,double u,double v,int depth,Count& cnt){
    cnt.count++;cnt.deep=max(cnt.deep,depth);double m=(l+r)/2,n=(u+v)/2;
    H ds(l-m,r-m),du=H(u-n,v-n)*pi/H(2*N);bool radial=(r-l>=v-u);
    try{
        auto mid=at_gram(p,a,H(m),H(n));auto wide=at_gram(p,a,H(l,r),H(u,v));
        double lowest=INFINITY,ratio=-1;int active=-1;
        for(int j=0;j<4;j++){
            check_jet(mid.row[j],2);check_jet(wide.row[j],2);
            if(mid.row[j].w[0][0].b<0){
                cout<<"negative_gram_row "<<piece<<" "<<a<<" "<<m<<" "<<n<<" "<<j<<" "<<mid.row[j].w[0][0].b<<"\n"<<flush;return false;
            }
            const auto& W=wide.row[j];const auto& M=mid.row[j];
            const H Q=middle_box(M,W,ds,du);check_interval(Q);double lo=max(W.w[0][0].a,Q.a);
            H simple=M.w[0][0]+W.w[1][0]*ds+W.w[0][1]*du;check_interval(simple);lo=max(lo,simple.a);
            if(!isfinite(lo))throw domain_error("nonfinite certified lower endpoint");
            lowest=min(lowest,lo);
            if(lo<=0){
                double S=magnitude(M.w[1][0])*ds.b+magnitude(W.w[2][0])*ds.b*ds.b;
                double U=magnitude(M.w[0][1])*du.b+magnitude(W.w[0][2])*du.b*du.b;
                double t=(S+U)/max(1e-270,abs(M.w[0][0].a));
                if(t>ratio){ratio=t;active=j;radial=(S>U);}
            }
        }
        if(isfinite(lowest)&&lowest>0){cnt.low=min(cnt.low,lowest);cnt.leaf++;return true;}
        if(active<0)throw runtime_error("nonfinite Sylvester row");
    }catch(const domain_error&){}
    if(depth>=34){
        cout<<"unresolved_gram "<<piece<<" "<<a<<" "<<l<<" "<<r<<" "<<u<<" "<<v<<"\n"<<flush;return false;
    }
    if(radial&&r-l<1e-11)radial=false;
    return radial?(verify(p,piece,a,l,m,u,v,depth+1,cnt)&&verify(p,piece,a,m,r,u,v,depth+1,cnt)):
        (verify(p,piece,a,l,r,u,n,depth+1,cnt)&&verify(p,piece,a,l,r,n,v,depth+1,cnt));
}
int main(int argc,char** argv){try{
    if(argc!=7&&argc!=9)throw runtime_error("shape material epsilon_in_millionths mode piece_range_or_probe");
    char load[]="load",zero[]="0",one[]="1";char* cli[]={argv[0],argv[1],load,zero,one};
    if(load_cartesian_world(5,cli)!=0)throw runtime_error("Cartesian input did not load");
    gram_packet(argv[2]);int e=stoi(argv[3]);if(e<=0||e>=1000000)throw runtime_error("epsilon");epsGram=frac(e,1000000);
    cout<<setprecision(17);string mode=argv[4];int piece=stoi(argv[5]);if(piece<0||piece>=(int)gram_cells.size())throw runtime_error("piece");
    auto probe=[&](int j,int a,double s,double u){
        if(j<0||j>=(int)gram_cells.size()||a<0||a>=N||s<0||s>1||u<a||u>a+1)throw runtime_error("point outside cell");
        int piece=j;
        auto P=gram_cells[piece];auto m=at_gram(P,a,H(s),H(u));
        for(const J& z:m.P)check_jet(z,3);for(const J& z:m.I)check_jet(z,2);for(const J& z:m.T)check_jet(z,2);for(const J& z:m.row)check_jet(z,2);
        auto say=[](H x){check_interval(x);cout<<" "<<x.a<<" "<<x.b;};cout<<"point "<<piece<<" "<<a;
        for(auto z:m.P){say(z.w[0][0]);say(z.w[1][0]/P.w);say(z.w[0][1]);}
        for(const auto& z:m.I)say(z.w[0][0]);for(const auto& z:m.T)say(z.w[0][0]);for(const auto& z:m.row)say(z.w[0][0]);cout<<"\n";
    };
    if(mode=="point"&&argc==9){probe(piece,stoi(argv[6]),stod(argv[7]),stod(argv[8]));return 0;}
    if(mode=="probes"&&argc==7){int j,a;double v,u;while(cin>>j>>a>>v>>u)probe(j,a,v,u);if(!cin.eof())throw runtime_error("invalid probe");return 0;}
    int end=stoi(argv[6]);if(mode!="range"||argc!=7||end<=piece||end>(int)gram_cells.size())throw runtime_error("invalid range");
    for(int p=piece;p<end;p++){
        Count c;bool ok=true;for(int a=0;a<N&&ok;a++)ok=verify(gram_cells[p],p,a,0,1,a,a+1,0,c);
        cout<<"gram_piece "<<p<<" of "<<gram_cells.size()<<" ok "<<ok<<" tested "<<c.count<<" leaves "<<c.leaf<<" depth "<<c.deep<<" lower "<<c.low<<"\n"<<flush;
        if(!ok)return 1;
    }
    return 0;
}catch(const exception& e){cerr<<e.what()<<"\n";return 2;}}
