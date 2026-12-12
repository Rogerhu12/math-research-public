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
void point_diagnosis(int i,int j,const Tile&r){
    if(r.k1!=r.k0+1||relativeNormal[r.k0]!=0.)return;
    for(double x:array<double,3>{r.x0,(r.x0+r.x1)/2,r.x1})
    for(double y:array<double,3>{r.y0,(r.y0+r.y1)/2,r.y1})
    for(double z:array<double,3>{r.a,(r.a+r.b)/2,r.b}){
        Tile t{x,x,y,y,r.k0,r.k1,0,z,z};Tang A;if(!supported_initial(i,j,t,A))continue;
        Tang T=tangent_box(i,j,t,false);auto g=gram(A);double c=mid(g[1])/mid(g[0]),f=1/sqrt(mid(g[0])),h=1/sqrt(mid(g[2])-c*c*mid(g[0]));
        if(!isfinite(f)||!isfinite(h))continue;auto B=gram(whiten(T,f,c,h));
        double theta=.5*atan2(2*mid(B[1]),mid(B[0])-mid(B[2]));
        for(int side=0;side<2;side++){
            double co=side?cos(theta):-sin(theta),si=side?sin(theta):cos(theta);
            double v=f*co-c*h*si,w=h*si;V3 aa,bb;for(int m=0;m<3;m++){aa[m]=v*T[0][m]+w*T[1][m];bb[m]=v*A[0][m]+w*A[1][m];}
            I den=norm2(bb);if(den.l<=0)continue;I value=sq(actual_scale(t))*norm2(aa)/den;I err=side?value-I(1):I(1)-value;
            if(err.l>tolerance){
                #pragma omp critical(point_info)
                {point_log<<i<<" "<<j<<" "<<x<<" "<<y<<" "<<r.k0<<" "<<z<<" "<<side<<" "<<err.l<<"\n";}
            }
        }
    }
}