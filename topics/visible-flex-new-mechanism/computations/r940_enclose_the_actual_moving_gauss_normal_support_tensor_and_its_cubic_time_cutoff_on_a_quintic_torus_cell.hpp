vector<double> time_knots,scale_knots,scale_values;ofstream point_log;
void load_actual_scale_knots(){
    int nt,ns;ifstream f("genuine-scales.meta");if(!(f>>nt)||nt!=physical.nt)throw 91;
    time_knots.resize(nt);for(auto&v:time_knots)if(!(f>>v))throw 91;
    if(!(f>>ns)||ns<2)throw 91;scale_knots.resize(ns);scale_values.resize(ns);
    for(int j=0;j<ns;j++)if(!(f>>scale_knots[j]>>scale_values[j])||scale_values[j]<=0)throw 91;
    point_log.open("world/directed-point-stress-indicators.txt");point_log<<setprecision(17);
}
I actual_scale(const Tile&t){
    I a(time_knots[t.k0]),b(time_knots[t.k1]);I T=a+I(t.a,t.b)*(b-a);bool seen=false;I res;
    int k=max(0,int(upper_bound(scale_knots.begin(),scale_knots.end(),T.l)-scale_knots.begin())-1);
    for(int j=k;j+1<int(scale_knots.size())&&scale_knots[j]<=T.h;j++){
        double l=max(T.l,scale_knots[j]),u=min(T.h,scale_knots[j+1]);if(l>u)continue;
        I w=clip01((I(l,u)-I(scale_knots[j]))/(I(scale_knots[j+1])-I(scale_knots[j])));
        I s=lerp(I(scale_values[j]),I(scale_values[j+1]),w);res=seen?hull(res,s):s;seen=true;
    }
    if(!seen)throw 93;return res;
}

I end_collar;
void read_collar(){
    ifstream f("true-end-collar.txt");double l,u;
    if(!(f>>l>>u)||l<=0||u<l||u>time_knots[1])throw 119;
    end_collar=I(l,u);
}
bool moving_supported(int i,int j,const Tile&t,I scale,I taper,Tang&newT){
    I u(t.x0,t.x1),v(t.y0,t.y1);auto jet=[&](int dx,int dy){auto left=power_value(physical,t.k0,t.k0,i,j,u,v,dx,dy),right=power_value(physical,t.k1,t.k1,i,j,u,v,dx,dy);
        for(int c=0;c<3;c++)left[c]=lerp(left[c],right[c],I(t.a,t.b));
        return left;};
    Tang T={jet(1,0),jet(0,1)};newT=T;for(auto& row:newT)for(auto& x:row)x=x*scale;if(taper.h==0)return true;V3 N=crossv(T[0],T[1]);I det=norm2(N);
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
            for(int k=0;k<3;k++)newT[d][k]=newT[d][k]+taper*e.weight*(transverse*dN[d][k]+second*dz*v[k]);
        }
    }
    return true;
}


bool late_bernstein_window(int i,int j,const Tile&t,const Tang&initial,double f,double c,double h){
    I left(time_knots[t.k0]),duration=I(time_knots[t.k1])-left;
    I span=left+I(t.a,t.b)*duration;
    if(span.l<end_collar.h)return false;
    Tile l=t,r=t;l.a=l.b=0;r.a=r.b=1;
    Tang tx=whiten(tangent_box(i,j,l,false),f,c,h),ty=whiten(tangent_box(i,j,r,false),f,c,h);
    auto ref=gram(whiten(initial,f,c,h));
    int idx=max(0,int(upper_bound(scale_knots.begin(),scale_knots.end(),span.l)-scale_knots.begin())-1);
    bool used=false;
    for(int k=idx;k+1<int(scale_knots.size())&&scale_knots[k]<=span.h;k++){
        double x=max(span.l,scale_knots[k]),y=min(span.h,scale_knots[k+1]);if(x>y)continue;
        used=true;I ul=clip01((I(x)-left)/duration),ur=clip01((I(y)-left)/duration);
        auto sc=[&](double x){I w=clip01((I(x)-I(scale_knots[k]))/(I(scale_knots[k+1])-I(scale_knots[k])));return lerp(I(scale_values[k]),I(scale_values[k+1]),w);};
        I sl=sc(x),sr=sc(y);array<Tang,3>b;
        for(int z=0;z<2;z++)for(int m=0;m<3;m++){
            I a=lerp(tx[z][m],ty[z][m],ul),d=lerp(tx[z][m],ty[z][m],ur);
            b[0][z][m]=sl*a;b[1][z][m]=(sl*d+sr*a)/I(2);b[2][z][m]=sr*d;
        }
        constexpr int b2[]={1,2,1},b4[]={1,4,6,4,1};
        for(int n=0;n<=4;n++){
            array<I,3>G{},L,U;
            for(int z=max(0,n-2);z<=min(n,2);z++){
                int v=n-z;I w=I(b2[z]*b2[v])/I(b4[n]);
                G[0]=G[0]+w*ip(b[z][0],b[v][0]);G[1]=G[1]+w*ip(b[z][0],b[v][1]);G[2]=G[2]+w*ip(b[z][1],b[v][1]);
            }
            for(int e=0;e<3;e++){L[e]=G[e]-(I(1)-I(tolerance))*ref[e];U[e]=(I(1)+I(tolerance))*ref[e]-G[e];}
            if(!pd(L[0],L[1],L[2])||!pd(U[0],U[1],U[2]))return false;
        }
    }
    return used;
}
bool supported_window(int i,int j,const Tile&t,bool&negative){
    negative=false;
    if(t.k1!=1+t.k0)return false;
    I s=actual_scale(t),time=I(time_knots[t.k0])+I(t.a,t.b)*(I(time_knots[t.k1])-I(time_knots[t.k0]));
    I tap=clip01(I(1)-time/end_collar);tap=tap*sq(tap);
    Tang A,T;if(!supported_initial(i,j,t,A)||!moving_supported(i,j,t,s,tap,T))return false;
    auto g=gram(A);double c=mid(g[1])/mid(g[0]),f=1/sqrt(mid(g[0])),h=1/sqrt(mid(g[2])-c*c*mid(g[0]));
    if(!isfinite(f)||!isfinite(h)||!isfinite(c)||f<=0||h<=0)return false;
    auto G=gram(whiten(T,f,c,h)),ref=gram(whiten(A,f,c,h));array<I,3>L,U;
    for(int k=0;k<3;k++){L[k]=G[k]-(I(1)-I(tolerance))*ref[k];U[k]=(I(1)+I(tolerance))*ref[k]-G[k];}
    auto neg=[](const array<I,3>&p){return p[0].h<0||p[2].h<0||(p[0]*p[2]-sq(p[1])).h<0;};
    negative=neg(L)||neg(U);
    if(pd(L[0],L[1],L[2])&&pd(U[0],U[1],U[2]))return true;
    return !negative&&late_bernstein_window(i,j,t,A,f,c,h);
}
