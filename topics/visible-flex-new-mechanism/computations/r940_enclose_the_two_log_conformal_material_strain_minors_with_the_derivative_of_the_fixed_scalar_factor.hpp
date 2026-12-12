// A centered first-order enclosure of both principal minors on one true time edge.
using Sym3 = array<I,3>;
struct MetricDerivatives {Sym3 form;array<Sym3,3> derivative;};
MetricDerivatives metric_derivatives(const Grid&g,int i,int j,const Tile&t,bool moving){
    I u(t.x0,t.x1),v(t.y0,t.y1),s(t.a,t.b);
    auto value=[&](int dx,int dy,V3* change){
        int k=moving?t.k0:0;
        V3 first=power_value(g,k,k,i,j,u,v,dx,dy);
        if(!moving){if(change)*change=V3{};return first;}
        V3 last=power_value(g,k+1,k+1,i,j,u,v,dx,dy),out;
        for(int e=0;e<3;e++){
            if(change)(*change)[e]=last[e]-first[e];
            out[e]=lerp(first[e],last[e],s);
        }
        return out;
    };
    Tang T,Dt;
    T[0]=value(1,0,&Dt[0]);T[1]=value(0,1,&Dt[1]);
    V3 xy=value(1,1,nullptr);
    array<Tang,3> D{{Tang{value(2,0,nullptr),xy},Tang{xy,value(0,2,nullptr)},Dt}};
    MetricDerivatives z;z.form=gram(T);
    for(int a=0;a<3;a++)z.derivative[a]={2*ip(T[0],D[a][0]),ip(T[0],D[a][1])+ip(D[a][0],T[1]),2*ip(T[1],D[a][1])};
    return z;
}
Sym3 material_center(const Grid&g,int i,int j,const Tile&t,bool moving){
    return gram(two_jets(g,i,j,t,moving));
}
bool centered_minor_test(int i,int j,const Tile&t,bool&negative){
    negative=false;
    if(t.k1!=t.k0+1)return false;
    Tile pt=t;
    pt.x0=pt.x1=(t.x0+t.x1)*.5;pt.y0=pt.y1=(t.y0+t.y1)*.5;pt.a=pt.b=(t.a+t.b)*.5;
    // Differences from the represented center are enclosed, including possible midpoint rounding.
    array<I,3> radius{(I(t.x0,t.x1)-I(pt.x0))/I(physical.nx),(I(t.y0,t.y1)-I(pt.y0))/I(physical.ny),I(t.a,t.b)-I(pt.a)};
    auto M=metric_derivatives(physical,i,j,t,true),A=metric_derivatives(shears[0],i,j,t,false),B=metric_derivatives(shears[1],i,j,t,false);
    auto m=material_center(physical,i,j,pt,true),a=material_center(shears[0],i,j,pt,false),b=material_center(shears[1],i,j,pt,false);
    bool positive=true;
    for(int side:{0,1}){
        I raw=(side?(I(1)+I(tolerance)):(I(1)-I(tolerance)))*I(factor);
        I f0=raw*exp_logjet(logjet(i,j,I(pt.x0),I(pt.y0),0,0));
        I factor2=raw*exp_logjet(logjet(i,j,I(t.x0,t.x1),I(t.y0,t.y1),0,0));
        auto diff=[&](I x,I y,I z,I scale){I ref=scale*((I(1)-I(weight1))*y+I(weight1)*z);return side?ref-x:x-ref;};
        Sym3 center,box;
        for(int e=0;e<3;e++){
            center[e]=diff(m[e],a[e],b[e],f0);box[e]=diff(M.form[e],A.form[e],B.form[e],factor2);
        }
        I dc=center[0]*center[2]-sq(center[1]);
        if(center[0].h<0||center[2].h<0||dc.h<0){negative=true;return false;}
        I first=center[0],det=dc;
        for(int k=0;k<3;k++){
            Sym3 v;
            I df=(k==2)?I(0):logjet(i,j,I(t.x0,t.x1),I(t.y0,t.y1),k==0,k==1);
            for(int e=0;e<3;e++)v[e]=diff(M.derivative[k][e],A.derivative[k][e]+df*A.form[e],B.derivative[k][e]+df*B.form[e],factor2);
            first=first+radius[k]*v[0];
            det=det+radius[k]*(v[0]*box[2]+box[0]*v[2]-2*box[1]*v[1]);
        }
        if(first.l<=0||det.l<=0)positive=false;
    }
    return positive;
}
