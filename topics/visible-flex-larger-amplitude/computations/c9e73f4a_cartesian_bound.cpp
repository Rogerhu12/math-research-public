// The original consumer supplies directed scalar, jet, roll and third-derivative arithmetic.
#define main archived_curvature_main
#include "c9e73f4a_curvature_bound.cpp"
#undef main
struct Mode { int k; vector<H> q; };
struct Block { Piece base; bool exact; array<vector<Mode>,3> world,cartesian; vector<Mode> factor; };
int KM;
vector<Block> data7;
H choose_small(int n,int k){
    int a=1;
    for(int j=1;j<=k;j++)a=a*(n-j+1)/j;
    return H(a);
}
vector<Mode> modes_in(istream& f){
    int n;if(!(f>>n)||n<0||n>129)throw domain_error("invalid angular count");
    vector<Mode> out;
    for(int j=0;j<n;j++){
        int k,d;if(!(f>>k>>d)||k<0||k>KM||d<0||d>12)throw domain_error("invalid power entry");
        Mode m{k,{}};for(int i=0;i<=d;i++)m.q.push_back(input(f));out.push_back(m);
    }
    return out;
}
J fourier(const vector<Mode>& modes,int a,H s,H v,bool odd){
    H delta=(v-H(a+.5))*(pi/H(2*N));J ans;
    for(const auto& term:modes){
        int k=term.k;auto [z,w]=sc(delta*H(k));
        H cc=trig[a][k][0]*w-trig[a][k][1]*z,ss=trig[a][k][1]*w+trig[a][k][0]*z;
        array<H,4> cs={cc,-ss*k,-cc*(k*k)/2,ss*(k*k*k)/6};
        array<H,4> sn={ss,cc*k,-ss*(k*k)/2,-cc*(k*k*k)/6};
        auto angular=odd?sn:cs;
        for(int i=0;i<=3&&i<(int)term.q.size();i++){
            H val(0);
            for(int j=(int)term.q.size()-1;j>=i;j--)val=val*s+term.q[j]*choose_small(j,i);
            for(int b=0;b+i<=3;b++)ans.w[i][b]=ans.w[i][b]+val*angular[b];
        }
    }
    return ans;
}
array<J,3> body(const Block& p,int a,H s,H u){
    array<J,3> X;
    if(p.exact){for(int k=0;k<3;k++)X[k]=fourier(p.world[k],a,s,u,k==1);}
    else X=jets(p.base,a,s,u);
    J f=fourier(p.factor,a,s,u,false);
    for(int k=0;k<3;k++){
        X[k]=X[k]*f;
        if(!p.cartesian[k].empty())X[k]=X[k]+fourier(p.cartesian[k],a,s,u,k==1);
    }
    return X;
}
enum class Test{Diameter,Tube};
H fixed_upper=frac(256923,100000),fixed_curvature=frac(38922,10000);
H fixed_reach=frac(2569235,10000000),fixed_lower=frac(256920,100000);
H Dupper(){return fixed_upper;}
H Ctest(){return fixed_curvature;}
H Rtest(){return fixed_reach;}
H Dlower(){return fixed_lower;}
vector<D> rows7(const array<J,3>& x,Test which,H C){
    D zero{H(0),H(0),H(0)};V X=diff(x,0,0);
    if(which==Test::Diameter)return {D{sq(Dupper()/2),H(0),H(0)}-dot(X,X)};
    V S=diff(x,1,0),T=diff(x,0,1),SS=diff(x,2,0),ST=diff(x,1,1),TT=diff(x,0,2),n=cross(T,S);
    D n2=dot(n,n);n2.x=sq(n[0].x)+sq(n[1].x)+sq(n[2].x);
    if(n2.x.a<=0)throw domain_error("wide orientation interval");
    D area=posroot(n2),k=area*D{C,H(0),H(0)};
    D E=k*dot(S,S),F=k*dot(S,T),G=k*dot(T,T),e=dot(n,SS),f=dot(n,ST),g=dot(n,TT);
    V ax=X,an=n;D weight{H(0x1.398cfc3eb92fcp-2),H(0),H(0)};
    ax[0]=ax[0]*weight;an[0]=an[0]*weight;
    D h=area*dot(ax,n)-D{Rtest(),H(0),H(0)}*dot(n,an);
    return {E+e,(E+e)*(G+g)-(F+f)*(F+f),E-e,(E-e)*(G-g)-(F-f)*(F-f),h};
}
struct Audit {long tested=0,leaves=0;int deepest=0;double lower=INFINITY;};
bool tile7(const Block& p,int a,double sl,double sh,double ul,double uh,Test t,int depth,Audit& z){
    double sm=(sl+sh)*.5,um=(ul+uh)*.5;
    z.tested++;z.deepest=max(z.deepest,depth);
    try{
        auto wide=rows7(body(p,a,H(sl,sh),H(ul,uh)),t,Ctest());double lo=INFINITY;
        for(const auto& e:wide)lo=min(lo,e.x.a);
        if(lo<=0){
            auto point=body(p,a,H(sm),H(um));auto mid=rows7(point,t,Ctest());
            H ds(sl-sm,sh-sm),du=H(ul-um,uh-um)*pi/(2*N);lo=INFINITY;
            for(size_t i=0;i<mid.size();i++){
                if(mid[i].x.b<0){
                    auto refute=rows7(point,t,H(10)/Dlower());
                    cout<<"negative_point "<<(int)t<<" row "<<i<<" t_interval "<<p.base.l.a<<" "<<p.base.r.b
                        <<" local_s "<<sm<<" angle_cell "<<a<<" angle_coordinate "<<um
                        <<" test_upper "<<mid[i].x.b<<" cutoff_10_over_Dlower_upper "<<refute[i].x.b<<"\n"<<flush;
                    return false;
                }
                H mean=mid[i].x+wide[i].s*ds+wide[i].u*du;
                lo=min(lo,max(wide[i].x.a,mean.a));
            }
        }
        if(lo>0){z.leaves++;z.lower=min(z.lower,lo);return true;}
    }catch(const domain_error&){}
    if(depth>=32){
        cout<<"unresolved "<<(int)t<<" "<<p.base.l.a<<" "<<a<<" "<<sl<<" "<<sh<<" "<<ul<<" "<<uh<<"\n"<<flush;return false;
    }
    if(sh-sl>=uh-ul)return tile7(p,a,sl,sm,ul,uh,t,depth+1,z)&&tile7(p,a,sm,sh,ul,uh,t,depth+1,z);
    return tile7(p,a,sl,sh,ul,um,t,depth+1,z)&&tile7(p,a,sl,sh,um,uh,t,depth+1,z);
}
#ifndef VISIBLE_CARTESIAN_ENTRY
#define VISIBLE_CARTESIAN_ENTRY main
#endif
int VISIBLE_CARTESIAN_ENTRY(int argc,char** argv){try{
    if(argc!=5&&argc!=7)throw runtime_error("packet with geometry mode and arguments");
    ifstream f(argv[1]);int P,wi;f>>P>>K>>M>>N>>KM>>wi;
    if(K!=26||M!=11||N!=256||KM!=128||P<80||P>400||wi<0||wi>=P)throw runtime_error("unexpected dimensions");
    H center=input(f);for(auto& x:cap)x=input(f);
    for(int i=0;i<P;i++){
        Block p;p.base.l=input(f);p.base.r=input(f);p.base.width=input(f);f>>p.exact>>p.base.roll;
        if(!f||p.base.width.a<=0)throw runtime_error("invalid piece");
        if(p.exact){for(auto& m:p.world)m=modes_in(f);}
        else{
            for(int h=0;h<4;h++)p.base.tab[h].resize(h==3?M+1:K+1);
            for(int d=0;d<=3;d++)for(int h=0;h<3;h++)for(auto& q:p.base.tab[h])q.p[d]=input(f);
            for(int d=0;d<=3;d++)for(auto& q:p.base.tab[3])q.p[d]=input(f);
        }
        p.factor=modes_in(f);data7.push_back(p);
    }
    trig.assign(N,Trig(KM+1));for(auto& t:trig)for(auto& v:t)for(auto& h:v)h=input(f);
    H coord(0);int cell=0;string tag;
    if(f>>tag){
        if(tag!="GEOMETRY1")throw runtime_error("unknown geometry profile");
        fixed_lower=input(f);fixed_upper=input(f);fixed_curvature=input(f);fixed_reach=input(f);coord=input(f);
        if(fixed_lower.a<=0||fixed_lower.b>=fixed_upper.a||fixed_curvature.a<=0||
           (fixed_curvature*fixed_reach).b>=1||(10*fixed_reach-fixed_upper).a<=0)
            throw runtime_error("incompatible geometry profile");
        cell=static_cast<int>(floor(.5*(coord.a+coord.b)));
        if(cell<0||cell>=N||coord.a<cell||coord.b>cell+1)throw runtime_error("invalid witness cell");
        if(f>>tag){
            if(tag!="CARTESIAN3")throw runtime_error("unknown physical tail");
            for(auto& p:data7)for(auto& c:p.cartesian)c=modes_in(f);
            if(!f||f>>tag)throw runtime_error("incomplete or trailing physical coefficients");
        }
    }
    V X=diff(body(data7[wi],cell,center,coord),0,0);H dd=sq(Dlower()/2);
    H wr=sq(X[0].x)+sq(X[1].x)+sq(X[2].x)-dd;
    if(wr.a<=0)throw runtime_error("lower diameter witness inconclusive");
    cout<<setprecision(17)<<"D_lower_verified "<<Dlower().a<<" squared_radius_margin "<<wr.a<<"\n";
    const string task=argv[2];
    if(task=="load"&&argc==5)return 0;
    if(task=="point"){
        if(argc!=7)throw runtime_error("packet point piece local_s angle_cell_coordinate curvature_numerator_1e8");
        int piece=stoi(argv[3]),numer=stoi(argv[6]);double s=stod(argv[4]),u=stod(argv[5]);int a=(int)floor(u);
        if(piece<0||piece>=P||s<0||s>1||a<0||a>=N||numer<=0)throw runtime_error("invalid point witness");
        auto q=body(data7[piece],a,H(s),H(u));H low=frac(numer,100000000);
        auto probe=[&](H k){
            auto v=rows7(q,Test::Tube,k);double worst=INFINITY;int at=-1;
            for(int i=0;i<4;i++)if(v[i].x.b<worst){worst=v[i].x.b;at=i;}
            if(worst>=0)throw runtime_error("point curvature lower bound inconclusive");
            cout<<"negative_curvature_pencil "<<at<<" upper "<<worst<<" cutoff_upper "<<k.b<<"\n";
        };
        probe(low);probe(H(10)/Dlower());H margin=Dlower()*low-10;
        if(margin.a<=0)throw runtime_error("strict curvature-diameter gap inconclusive");
        cout<<"point_verified piece "<<piece<<" local_s "<<s<<" angle_coordinate "<<u
            <<" curvature_numerator "<<numer<<" product_minus_ten_lower "<<margin.a<<"\n";return 0;
    }
    if(argc!=5||(task!="diameter"&&task!="tube"))return 2;
    Test t=task=="diameter"?Test::Diameter:Test::Tube;
    int shard=stoi(argv[3]),count=stoi(argv[4]);if(shard<0||count<1||shard>=count)return 2;
    bool all=true;
    for(int j=shard;j<P;j+=count){
        Audit z;bool pass=true;
        for(int a=0;a<N&&pass;a++)pass=tile7(data7[j],a,0.,1.,a,a+1,t,0,z);
        cout<<"piece "<<j<<" of "<<P<<" "<<task<<" ok "<<pass<<" tested "<<z.tested<<" leaves "<<z.leaves
            <<" depth "<<z.deepest<<" lower "<<z.lower<<"\n"<<flush;all&=pass;
    }
    return all?0:1;
}catch(const exception& e){cerr<<e.what()<<"\n";return 2;}}
