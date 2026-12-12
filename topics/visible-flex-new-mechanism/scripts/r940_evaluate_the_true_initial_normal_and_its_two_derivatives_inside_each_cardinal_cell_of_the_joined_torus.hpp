using JetPair=array<V3,2>;
struct NormalTerm {V3 e;I weight;I cut;bool cubic;};
vector<NormalTerm> normal_terms;
thread_local map<array<double,4>,Tang> initial_reference_cache;
V3 crossv(const V3&a,const V3&b){
    return {a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};
}
void load_normal_terms(){
    ifstream f("actual-initial-support.meta");long long rn,rd;int n;
    if(!(f>>rn>>rd>>n)||rn<=0||rd<=0||rn>=(1LL<<53)||rd>=(1LL<<53)||n<1)throw 51;
    I radius=I(double(rn))/I(double(rd));
    for(int k=0;k<n;k++){
        long long a,b,c,x,den,cut;if(!(f>>a>>b>>c>>x>>den>>cut)||den<=0||den>=(1LL<<53))throw 52;
        V3 e={I(double(a)),I(double(b)),I(double(c))};I h=root(norm2(e));
        for(I&v:e)v=v/h;
        normal_terms.push_back({e,radius*(I(double(x))/I(double(den))),I(double(cut))/I(1024),cut<0});
    }
}
bool supported_initial(int i,int j,const Tile&t,Tang&newT){
    array<double,4> key={t.x0,t.x1,t.y0,t.y1};auto found=initial_reference_cache.find(key);
    if(found!=initial_reference_cache.end()){newT=found->second;return true;}
    I u(t.x0,t.x1),v(t.y0,t.y1);auto jet=[&](int dx,int dy){return power_value(physical,0,0,i,j,u,v,dx,dy);};
    Tang T={jet(1,0),jet(0,1)};newT=T;V3 N=crossv(T[0],T[1]);I det=norm2(N);
    if(det.l<=0)return false;I area=root(det);for(I&c:N)c=both(c/area,I(-1,1));
    auto dual0=crossv(T[1],N),dual1=crossv(N,T[0]);I xx=ip(N,jet(2,0)),xy=ip(N,jet(1,1)),yy=ip(N,jet(0,2));Tang dN;
    for(int k=0;k<3;k++){
        dN[0][k]=-(xx*dual0[k]+xy*dual1[k])/area;
        dN[1][k]=-(xy*dual0[k]+yy*dual1[k])/area;
    }
    for(const auto&e:normal_terms){
        I z=both(ip(N,e.e),I(-1,1));I transverse,second;
        if(e.cubic){transverse=-2*z*sq(z);second=6*z;}
        else{
            if(z.h<=e.cut.l&&z.l>=-e.cut.l)continue;
            I sign=z.l>=0?I(1):(z.h<=0?I(-1):I(-1,1));
            I az=z.l>=0?z:(z.h<=0?-z:I(0,max(-z.l,z.h)));
            I d=I(1)-e.cut,y=clip01((az-e.cut)/d),y2=sq(y);
            transverse=-sign*(4*e.cut*y2*y+3*d*sq(y2))/(4-d);
            second=sign*12*y2/(d*(4-d));
        }
        V3 v;for(int k=0;k<3;k++)v[k]=e.e[k]-z*N[k];
        // The exact dN is tangent. In particular dN dot (e-zN) equals dN dot e.
        for(int d=0;d<2;d++){
            I dz=both(ip(dN[d],e.e),ip(dN[d],v));
            for(int k=0;k<3;k++)newT[d][k]=newT[d][k]+e.weight*(transverse*dN[d][k]+second*dz*v[k]);
        }
    }
    if(initial_reference_cache.size()<120000)initial_reference_cache.emplace(key,newT);
    return true;
}
void terminal_points(){
    int nx=physical.nx,ny=physical.ny;Grid terminal{5,nx,ny,3,1,{}};ifstream bin("earlier-terminal.f64",ios::binary);
    read_values(bin,terminal.c,size_t(nx)*ny*3);shears.push_back(std::move(terminal));
    ifstream p("terminal-comparison.txt");int count;double s;
    if(!(p>>count>>s)||count<1||!(s>0))throw 53;
    ofstream out("world/actual-terminal-rayleigh-intervals.txt");out<<setprecision(17);
    for(int l=0;l<count;l++){
        int i,j;double x0,x1,y0,y1;if(!(p>>i>>j>>x0>>x1>>y0>>y1))throw 54;
        Tile t{x0,x1,y0,y1,0,1,0,0,1};Tang a;initial_reference_cache.clear();box_power_cache.clear();
        if(!supported_initial(i,j,t,a))throw 55;
        for(int m=0;m<2;m++){
            auto&g=m==0?shears[0]:physical;int k=m==0?0:physical.nt-1;
            Tang b;for(int d=0;d<2;d++)b[d]=power_value(g,k,k,i,j,I(x0,x1),I(y0,y1),d==0,d==1);
            auto p0=gram(a);double c=mid(p0[1])/mid(p0[0]),f=1/sqrt(mid(p0[0]));
            double h=1/sqrt(mid(p0[2])-c*c*mid(p0[0]));Tang tw=whiten(b,f,c,h);auto v=gram(tw);
            double theta=.5*atan2(2*mid(v[1]),mid(v[0])-mid(v[2]));
            double v1=f*cos(theta)-c*h*sin(theta),v2=h*sin(theta);V3 n,q;
            for(int w=0;w<3;w++){n[w]=v1*b[0][w]+v2*b[1][w];q[w]=v1*a[0][w]+v2*a[1][w];}
            I rat=sq(I(s))*norm2(n)/norm2(q);out<<l<<" "<<m<<" "<<rat.l<<" "<<rat.h<<"\n";
        }
    }
    shears.clear();initial_reference_cache.clear();box_power_cache.clear();
}
